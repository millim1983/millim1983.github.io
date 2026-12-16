---
layout: post
title: "Kubernetes GPU 공유와 스케줄링 (time-slicing, MPS, MIG, DRA, Kueue)"
subtitle: "GPU 를 정수로만 노출하는 device plugin 에서 출발해 공유 방식별 격리와 분할 단위, DRA, 배치 스케줄러를 공식 문서로 정리하고 대기 시간을 M/M/c 로 계산한다"
categories: [design-architecture]
tags: [gpu-sharing, kubernetes, device-plugin, time-slicing, nvidia-mps, nvidia-mig, vgpu, dynamic-resource-allocation, kueue, volcano, queueing-theory]
toc: true
mermaid: false
math: true
status: published
date: 2026-12-16 20:57:32 +09:00
---

## 0. 이 글의 범위

이 글은 한정된 GPU 를 여러 작업이 나눠 쓰는 방법을 Kubernetes 기준으로 정리한 스터디 노트다. 근거는 글 끝 참고 자료의 공식 문서이고 확인일은 2026-12-15 이다.

2~3절은 NVIDIA 제품의 기능이고, 제조사가 자기 제품을 설명한 문서 기술이다. 다른 제조사 GPU 는 4절에서 다룬다.

GPU 장비 대수를 수요 분위수로 정하는 계산은 [온프레미스 LLM과 클라우드 LLM API 비용 비교](/design-architecture/cl-02-onprem-vs-cloud-llm-cost/) 글에 있다. 이 글은 그 GPU 를 클러스터 안에서 나누는 단계를 다룬다.

## 1. device plugin 과 정수 단위 GPU

Kubernetes 문서 Device Plugins(v1.26 부터 stable)에 따르면 device plugin 은 kubelet 에 등록하면서 자원 이름을 `vendor-domain/resourcetype` 형식으로 알린다. 문서가 드는 예는 `nvidia.com/gpu` 다.

같은 문서는 이렇게 노출된 확장 자원(extended resource)에 두 가지 차이를 적는다.

- 정수 자원으로만 지원하고 초과 할당(overcommit)할 수 없다.
- 장치를 컨테이너끼리 공유할 수 없다.

Kubernetes 문서 Schedule GPUs(최종 수정 2024-09-20)는 GPU 를 `limits` 에 적게 하고, `requests` 도 적으면 두 값이 같아야 한다고 정한다.

```yaml
resources:
  limits:
    nvidia.com/gpu: 1   # GPU 1장 전체
```

따라서 기본 구성에서 GPU 4장 노드는 GPU 를 1개씩 요청한 컨테이너를 4개까지만 받는다. 2절의 공유 방식은 이 정수 자원 1개가 가리키는 대상을 물리 GPU 한 장보다 작게 만드는 방법이다.

## 2. 공유 방식 네 가지 (NVIDIA 문서 기준)

### 2.1 time-slicing

NVIDIA GPU Operator 문서의 Time-Slicing GPUs in Kubernetes 장(설치 예시 버전 v26.7.3)은 time-slicing 을 초과 할당된 GPU 에 배치된 워크로드가 번갈아 실행되게 하는 기능으로 설명한다. 아래는 문서의 ConfigMap 예시 일부다.

```yaml
sharing:
  timeSlicing:
    resources:
      - name: nvidia.com/gpu
        replicas: 4
```

이 글은 이 설정에서 물리 GPU 1장이 `nvidia.com/gpu` 4개로 노출된다고 읽는다.

같은 장에 따르면 복제본(replica) 사이에 메모리 격리와 장애 격리가 없다. 공유 GPU 를 2개 이상 요청해도 그 수에 비례하는 연산량을 받는다는 보장이 없다. 지원 제품 목록은 이 장에 없고, MIG 를 지원하지 않는 구세대 GPU 에 공유 접근을 주는 방법이라는 설명이 있다.

### 2.2 MPS

NVIDIA MPS(Multi-Process Service) 문서(최종 갱신 2026-11-11)의 Architecture 장에 따르면 MPS 없이는 GPU 가 CUDA 컨텍스트별 작업 큐를 시분할 스케줄러로 처리하고, 서로 다른 컨텍스트의 작업은 동시에 실행되지 않는다. MPS 를 쓰면 MPS 서버 프로세스가 공유 자원을 중재해 클라이언트 프로세스들이 낸 작업이 동시에 스케줄된다.

같은 문서 When to Use MPS 장의 Considerations 절은 다음을 적는다(원문 항목 중 일부).

- 클라이언트 프로세스마다 GPU 주소 공간이 완전히 분리된다.
- 한 클라이언트가 낸 치명적 GPU 오류는 그 클라이언트와 GPU 를 함께 쓰는 모든 클라이언트에 보고된다.
- 클라이언트별 장치 메모리 상한을 걸 수 있고, 상한을 넘는 할당은 메모리 부족 오류를 받는다.
- MPS 서버 프로세스는 자기와 같은 UID 로 실행되는 클라이언트만 받는다.

같은 절의 Limits 항은 `CUDA_DEVICE_MAX_CONNECTIONS` 기본값 2 에서 장치당 클라이언트 CUDA 컨텍스트를 60개까지 지원한다고 적고, Limitations 항은 지원 운영체제를 Linux 와 QNX 로 한정한다.

Kubernetes 연결은 NVIDIA k8s-device-plugin README 가 다룬다. README 는 MPS 지원을 v0.15.0 기준 실험적(experimental)이라고 적는다.

### 2.3 MIG

NVIDIA MIG(Multi-Instance GPU) User Guide(최종 갱신 2026-11-04)의 Introduction 장은 MIG 를 GPU 한 장을 최대 7개의 GPU 인스턴스로 나누는 기능으로 정의한다. 같은 장은 인스턴스마다 따로 배정되는 자원으로 온칩 크로스바 포트, L2 캐시 뱅크, 메모리 컨트롤러, DRAM 주소 버스를 든다. 정해진(defined) 서비스 품질(QoS)과 장애 격리를 제공한다는 설명도 같은 장에 있다.

GPU Operator 문서의 GPU Operator with MIG 장에 따르면 `mig.strategy` 가 `single` 이면 MIG 장치를 `nvidia.com/gpu` 로, `mixed` 이면 `nvidia.com/mig-1g.10gb` 처럼 프로파일별 자원 이름으로 노출한다.

### 2.4 vGPU

NVIDIA vGPU 소프트웨어 사용자 가이드(최종 갱신 2026-12-11)는 vGPU 를 여러 가상머신(VM)이 물리 GPU 한 장에 동시에 직접 접근하게 하는 기능으로 설명한다. 앞의 세 방식은 Kubernetes 에서 컨테이너에 배정되고, vGPU 는 VM 에 배정된다.

GPU Operator 문서의 GPU Operator with KubeVirt 장에 따르면 vGPU 장치는 `nvidia.com/NVIDIA_A10-12Q` 같은 vGPU 유형별 이름으로 노출된다.

### 2.5 비교

| 방식 | 분할 단위 | 메모리 | 장애 격리 | 지원 GPU 제품 | 실행 환경 |
|---|---|---|---|---|---|
| time-slicing | `replicas` 설정값 | 격리 없음 | 없음 | 목록 없음 | 컨테이너 |
| MPS | 클라이언트 프로세스 | 주소 공간 분리, 상한 설정 | 같은 GPU 의 클라이언트 전체에 오류 보고 | 확인하지 못함 | Linux, QNX 의 프로세스 |
| MIG | MIG 프로파일 | 인스턴스별 배정 | 있음 | MIG User Guide 표 23행 | 컨테이너 |
| vGPU | vGPU 유형 | 확인하지 못함 | 확인하지 못함 | 확인하지 못함 | VM (KubeVirt) |

*NVIDIA 문서 기술을 옮긴 표다(제조사 문서). 「확인하지 못함」은 이 글이 연 페이지에 해당 서술이 없다는 뜻이다. time-slicing 과 MIG 의 실행 환경은 GPU Operator 문서 기준이다.*

## 3. MIG 프로파일 예

MIG User Guide 의 Supported GPU Products 표는 23행이다. 그중 2행을 옮기면 A30(24GB)은 최대 4개, H100-SXM5(80GB)는 최대 7개다.

같은 문서 Supported MIG Profiles 장의 H100 80GB 표는 7행이다. 미디어 확장(+me) 프로파일 1행을 뺀 6행은 아래와 같다. SM 은 streaming multiprocessor 의 약어로 쓰이며, 이 장은 약어를 풀이하지 않는다.

| 프로파일 | 메모리 비율 | SM 비율 | 만들 수 있는 인스턴스 수 |
|---|---|---|---|
| MIG 1g.10gb | 1/8 | 1/7 | 7 |
| MIG 1g.20gb | 1/4 | 1/7 | 4 |
| MIG 2g.20gb | 2/8 | 2/7 | 3 |
| MIG 3g.40gb | 4/8 | 3/7 | 2 |
| MIG 4g.40gb | 4/8 | 4/7 | 1 |
| MIG 7g.80gb | 전체 | 7/7 | 1 |

*비율 표기는 원문 그대로다(1/4 과 2/8 이 섞여 있다).*

이 글의 계산으로는 H100 80GB 를 3g.40gb 2개로 나누면 SM 은 3/7 씩 배정되고 1/7 은 어느 인스턴스에도 들어가지 않는다.

## 4. 다른 제조사 GPU 의 공유 기능

Intel GPU device plugin 문서(문서 버전 표기 없음)에 따르면 이 plugin 은 자원 이름 `gpu.intel.com/i915` 와 `gpu.intel.com/xe` 를 등록한다. 공유는 `-shared-dev-num` 옵션으로 켠다. 문서는 이 값을 같은 GPU 장치를 공유할 수 있는 컨테이너 수로 정의하고 기본값을 1 로 둔다. 1 보다 큰 값은 시간에 민감한 워크로드에 맞지 않는 것으로 표시한다. 공유 시 메모리 격리와 장애 격리에 대한 서술은 이 페이지에서 확인하지 못했다.

AMD GPU Operator 문서(1.5.1)의 Device Config Manager 장은 이 구성 요소가 AMD Instinct GPU 의 분할(partitioning) 설정을 맡는다고 적는다. 분할 방식은 ConfigMap 의 프로파일로 지정한다. 분할 모드 목록, 지원 제품, 격리 수준은 이 장에 없고 이 글은 그 내용이 있는 다른 문서를 열지 않았다.

## 5. Dynamic Resource Allocation(DRA)

Kubernetes 문서 Dynamic Resource Allocation(최종 수정 2026-07-27, 버전 메뉴의 첫 버전은 v1.37)은 DRA 를 Pod 사이에서 자원을 요청하고 공유하게 하는 기능으로 정의한다. 이 문서의 기능 상태 표기는 「Stable since Kubernetes v1.35」 이고, 처음 들어간 릴리스는 v1.30 이라고 적는다.

Kubernetes 문서 DRA API Objects 는 핵심 할당 기능의 API 종류로 DeviceClass, ResourceClaim, ResourceClaimTemplate, ResourceSlice 네 가지를 든다. ResourceSlice 는 노드에 붙은 장치를 나타내고 드라이버가 만든다. ResourceClaim 은 장치 접근 요청이다.

device plugin 과 다른 점은 요청 방식이다. DRA 문서에 따르면 Pod 는 자원 요청에 장치 수량을 적지 않고 ResourceClaim 을 참조한다. 받을 장치의 종류와 개수는 ResourceClaim 의 요청에 적는다(문서 예시의 `count: 1`). 여러 Pod 나 컨테이너가 같은 ResourceClaim 을 참조하면 같은 장치를 공유한다.

Kubernetes 문서 DRA Features(최종 수정 2026-10-31)의 기능 중 Partitionable devices 와 Consumable capacity 두 개는 기능 상태 표기가 모두 「Beta since Kubernetes v1.36; enabled by default」 다.

Partitionable devices 절은 논리 장치들이 물리 장치의 자원을 겹쳐 쓸 수 있고, 한 논리 장치가 할당되면 다른 장치를 쓸 수 없게 된다고 설명한다. 이 글은 MIG 프로파일 조합이 이 모양에 해당한다고 본다. Consumable capacity 는 독립된 ResourceClaim 여러 개가 같은 장치를 쓰게 한다.

DRA 문서에 따르면 Kubernetes 스케줄러는 DRA 자원에 대해 선점(preemption)을 지원하지 않는다. 우선순위가 높은 Pod 는 장치를 쓰던 Pod 가 끝나거나 삭제될 때까지 pending 상태로 남는다.

## 6. 배치 스케줄러의 큐, 쿼터, 선점

Kueue 문서(문서 버전 main)는 Kueue 를 쿼터와 작업의 쿼터 소비 방식을 관리하는 Kubernetes 네이티브 시스템으로 정의한다. 아래는 Cluster Queue 장의 개념 중 네 가지다.

| 개념 | Kueue 문서의 정의(요약) |
|---|---|
| ClusterQueue | 자원 풀을 관리하는 클러스터 범위 자원 |
| `nominalQuota` | ClusterQueue 가 특정 시점에 쓸 수 있는 자원량 |
| cohort | 같은 cohort 의 ClusterQueue 끼리 안 쓰는 쿼터를 빌림 |
| `borrowingLimit` | 빌릴 수 있는 최대량. 두지 않으면 cohort 전체 `nominalQuota` 합까지 빌림 |

Kueue 문서 Preemption 장은 선점을 다른 Workload 를 넣기 위해 이미 시작된 Workload 를 내보내는 과정으로 정의한다. 내보낼 수 있는 대상은 같은 ClusterQueue 안의 우선순위가 낮은 Workload, 그리고 같은 cohort 에서 `nominalQuota` 를 넘겨 쓰는 ClusterQueue 의 Workload 다. Cluster Queue 장에서 cohort 안 선점을 정하는 필드는 `reclaimWithinCohort` 이고 기본값은 `Never` 다.

Volcano 문서(문서 버전 Latest, 최종 갱신 2026-05-26)는 Queue 를 PodGroup 의 모음으로 정의한다. Queue 필드 중 두 개는 `deserved`(기대 자원량), `reclaimable`(초과 사용분을 다른 Queue 가 회수하도록 허용)이다.

이 글의 정리로는 Kueue 의 `nominalQuota` 와 Volcano 의 `deserved` 가 평소 몫이다. Kueue 의 cohort 차용과 `reclaimWithinCohort`, Volcano 의 `reclaimable` 은 남는 몫을 빌려주고 되찾는 설정이다.

## 7. 통계적 배경 (M/M/c 대기행렬)

GPU 를 팀별로 고정할 때, 한 풀로 합칠 때, 조각으로 나눌 때의 대기 시간 차이는 도착과 작업 길이에 가정을 두면 M/M/c 대기행렬로 근사해 계산할 수 있다. M/M/c 는 도착이 포아송 과정, 작업 길이가 지수분포, 동시에 작업 1건을 처리하는 단위가 $$c$$ 개인 모형이다. 이 글은 그 단위(GPU 또는 조각)를 처리 단위라 부른다.

시간당 도착 건수를 $$\lambda$$, 처리 단위 1개의 시간당 완료 건수를 $$\mu$$, 제공 부하를 $$a=\lambda/\mu$$, 이용률을 $$\rho=a/c$$ 라 한다. 도착한 작업이 기다릴 확률 $$P_w$$ 는 Erlang C 식이다.

$$
P_w=\frac{\dfrac{a^{c}}{c!}\cdot\dfrac{1}{1-\rho}}{\displaystyle\sum_{n=0}^{c-1}\frac{a^{n}}{n!}+\frac{a^{c}}{c!}\cdot\frac{1}{1-\rho}}
$$

평균 대기 시간 $$W_q$$ 와 평균 체류 시간 $$W$$(대기와 실행의 합)는 아래 식이다.

$$
W_q=\frac{P_w}{c\mu-\lambda},\qquad W=W_q+\frac{1}{\mu}
$$

예를 들어 네 팀이 시간당 0.75건씩 모두 3건의 작업을 내고, 물리 GPU 는 4장, GPU 1장을 통째로 쓸 때 평균 작업 길이는 1시간이라고 가정한다. 선착순이고 선점은 없다. GPU 를 2조각으로 나누면 처리 단위는 8개가 되고, 조각 1개의 처리 속도는 통째 GPU 의 $$s$$ 배($$0<s\le1$$)라고 둔다. $$s$$ 는 옆 조각의 사용 여부와 상관없는 상수로 둔다. 이 가정은 MIG 처럼 고정된 분할에 가깝고, 옆 작업이 없을 때 GPU 전체를 쓸 수 있는 방식에는 맞지 않는다. 아래는 계산 함수에서 이용률 검사 줄을 뺀 발췌다.

```python
def erlang_c(c, a):
    rho = a / c
    head = sum(a ** n / math.factorial(n) for n in range(c))
    top = a ** c / math.factorial(c) / (1 - rho)
    return top / (head + top)

def mmc(lam, mu, c):
    a = lam / mu
    pw = erlang_c(c, a)
    wq = pw / (c * mu - lam)
    return a / c, pw, wq, wq + 1 / mu
```

실행 출력이다.

```text
== 1. 전용 배정과 공용 풀 (GPU 4장, 도착 시간당 3건, 평균 작업 1시간) ==
  팀별 전용 M/M/1 x 4 (팀당 0.75건)         c=1  이용률 0.750  대기확률 0.750  평균대기   180.0분  평균체류   240.0분
  공용 풀 M/M/4                         c=4  이용률 0.750  대기확률 0.509  평균대기    30.6분  평균체류    90.6분
== 2. GPU 1장을 2조각으로 고정 분할한 경우 (처리 단위 8개), 조각 속도 s 별 ==
  2분할, 조각 속도 s=1.00                  c=8  이용률 0.375  대기확률 0.013  평균대기     0.2분  평균체류    60.2분
  2분할, 조각 속도 s=0.70                  c=8  이용률 0.536  대기확률 0.083  평균대기     1.9분  평균체류    87.6분
  2분할, 조각 속도 s=0.50                  c=8  이용률 0.750  대기확률 0.357  평균대기    21.4분  평균체류   141.4분
  2분할, 조각 속도 s=0.43                  c=8  이용률 0.875  대기확률 0.635  평균대기    88.9분  평균체류   228.9분
  2분할, 조각 속도 s=0.40                  c=8  이용률 0.938  대기확률 0.807  평균대기   242.2분  평균체류   392.2분
  2분할 평균체류가 공용 풀 M/M/4 와 같아지는 s = 0.680
== 3. 도착률을 바꾼 경우: 평균 체류(분)와 같아지는 s ==
  도착 1.0건/시간  M/M/4   60.4  2분할(s=0.50)  120.0  같아지는 s 0.993
  도착 2.0건/시간  M/M/4   65.2  2분할(s=0.50)  121.8  같아지는 s 0.920
  도착 3.0건/시간  M/M/4   90.6  2분할(s=0.50)  141.4  같아지는 s 0.680
  도착 3.6건/시간  M/M/4  178.2  2분할(s=0.50)  225.2  같아지는 s 0.522
  도착 3.9건/시간  M/M/4  627.1  2분할(s=0.50)  672.3  같아지는 s 0.501
== 4. 식 검산: 시뮬레이션 (seed 42, 작업 200,000건, 앞 10% 제외) ==
  공용 풀 M/M/4 평균대기  식 30.6분  시뮬레이션 30.5분
```

*출력의 s=0.43 행은 s=3/7 로 계산한 값이다.*

아래 셋은 위 가정 안에서만 성립한다.

첫째, GPU 4장을 네 팀에 1장씩 고정하면 평균 대기는 180.0분이고, 한 풀로 합치면 30.6분이다. 이 글은 6절의 cohort 차용을, `borrowingLimit` 을 두지 않고 회수 선점을 하지 않을 때 이 풀링에 가까워지는 설정으로 본다.

둘째, 고정 2분할의 효과는 $$s$$ 에 따라 방향이 바뀐다. 도착 시간당 3건에서 2분할의 평균 체류가 공용 풀(90.6분)보다 짧아지려면 $$s$$ 가 0.680 을 넘어야 한다. 이 경계는 도착률에 따라 0.993(시간당 1.0건)에서 0.501(3.9건)까지 움직인다.

셋째, 3절의 3g.40gb 2개 분할에서 속도가 SM 수에 비례하는 작업을 가정하면 $$s$$ 는 3/7 이다. 이때 평균 체류는 228.9분으로 공용 풀보다 길다. 실제 $$s$$ 는 이 글에서 재지 않았다.

이 모형은 지수분포가 아닌 작업 길이, 선점, 우선순위, 격리 없는 방식의 작업 간 간섭, 옆 작업이 없을 때 남는 연산을 쓰는 효과를 넣지 않았다. 따라서 둘째와 셋째 결과는 time-slicing 과 MPS 에 그대로 옮길 수 없다.

## 8. 선택 기준 (이 글의 정리)

아래 표는 2~6절의 서술을 요구 조건별로 다시 묶은 이 글의 정리다.

| 요구 조건 | 해당하는 방식 | 근거 절 |
|---|---|---|
| 작업 사이 메모리와 장애 격리 | NVIDIA MIG | 2.3 |
| VM 단위 배정 | NVIDIA vGPU | 2.4 |
| 격리 없이 나눠 써도 되는 작업 | NVIDIA time-slicing, Intel `-shared-dev-num` | 2.1, 4 |
| 같은 UID 의 프로세스 여러 개를 동시에 실행, 클라이언트별 메모리 상한 | NVIDIA MPS (device plugin 지원은 실험적) | 2.2 |
| AMD Instinct GPU 분할 | AMD Device Config Manager (격리 수준은 확인하지 못함) | 4 |
| 한 장치를 여러 Pod 가 ResourceClaim 으로 함께 참조, 겹치는 논리 장치 관리 | DRA (분할 관련 기능은 beta) | 5 |
| 팀별 몫, 빌려 쓰기, 선점 | Kueue 또는 Volcano 를 위 방식과 함께 사용 | 6 |

공유 방식은 자원 1개의 크기를, 배치 스케줄러는 그 자원을 받는 순서와 한도를 정한다.

## 9. AI와 사람의 역할

AI 에이전트는 공식 문서 페이지에서 서술과 표 값을 뽑고, M/M/c 스크립트를 작성해 실행한 출력을 본문에 옮겼다. 문서는 내용 추출 도구로 읽었으므로 표 값은 사람이 원문과 한 번 더 대조해야 한다.

사람이 할 일은 다음이다. 7절의 도착률, 작업 길이, $$s$$ 는 가정값이므로 자기 클러스터의 작업 로그와 실측으로 바꿔야 한다. 격리 수준은 보안 요구를 정하는 사람이 결정한다. 기능 단계는 적용 시점의 문서 버전에서 다시 확인해야 한다.

## 참고 자료

- Kubernetes, Device Plugins, https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/device-plugins/
- Kubernetes, Schedule GPUs, https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/
- Kubernetes, Dynamic Resource Allocation, https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/ (연 주소. 페이지 경로 표시는 /docs/concepts/resource-management/dynamic-resource-allocation/)
- Kubernetes, DRA API Objects, https://kubernetes.io/docs/concepts/resource-management/dynamic-resource-allocation/dra-api/
- Kubernetes, DRA Features, https://kubernetes.io/docs/concepts/resource-management/dynamic-resource-allocation/dra-features/
- NVIDIA, GPU Operator, Time-Slicing GPUs in Kubernetes, https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/gpu-sharing.html
- NVIDIA, GPU Operator, GPU Operator with MIG, https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/gpu-operator-mig.html
- NVIDIA, GPU Operator, GPU Operator with KubeVirt, https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/gpu-operator-kubevirt.html
- NVIDIA, MIG User Guide, Introduction, https://docs.nvidia.com/datacenter/tesla/mig-user-guide/introduction.html
- NVIDIA, MIG User Guide, Supported GPUs, https://docs.nvidia.com/datacenter/tesla/mig-user-guide/supported-gpus.html
- NVIDIA, MIG User Guide, Supported MIG Profiles, https://docs.nvidia.com/datacenter/tesla/mig-user-guide/supported-mig-profiles.html
- NVIDIA, Multi-Process Service, When to Use MPS, https://docs.nvidia.com/deploy/mps/when-to-use-mps.html
- NVIDIA, Multi-Process Service, Architecture, https://docs.nvidia.com/deploy/mps/architecture.html
- NVIDIA, k8s-device-plugin README, https://github.com/NVIDIA/k8s-device-plugin
- NVIDIA, Virtual GPU Software User Guide, Introduction to NVIDIA vGPU Software, https://docs.nvidia.com/vgpu/latest/grid-vgpu-user-guide/grid-vgpu-introduction.html
- Intel, Intel GPU device plugin for Kubernetes, https://intel.github.io/intel-device-plugins-for-kubernetes/cmd/gpu_plugin/README.html
- AMD, AMD GPU Operator Documentation, https://instinct.docs.amd.com/projects/gpu-operator/en/latest/
- AMD, AMD GPU Operator, Device Config Manager, https://instinct.docs.amd.com/projects/gpu-operator/en/latest/dcm/device-config-manager.html
- Kueue, Overview, https://kueue.sigs.k8s.io/docs/overview/
- Kueue, Cluster Queue, https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/
- Kueue, Preemption, https://kueue.sigs.k8s.io/docs/concepts/preemption/
- Volcano, Queue, https://volcano.sh/en/docs/queue/
