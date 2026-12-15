# cl-03 근거 메모 (Kubernetes GPU 공유와 스케줄링)

- 초안: `_drafts/deep/cl-03-gpu-sharing-scheduling-kubernetes.md`
- 확인일: 2026-12-15 (모든 행을 이 날 다시 열어 대조. 1차 열람은 2026-12-07)
- 열람 방법: WebFetch(페이지를 마크다운으로 바꿔 소형 모델이 발췌). 아래 「원문 문자열」은 그 도구가 원문 그대로라고 돌려준 문자열이다. 브라우저로 직접 본 것이 아니므로 발행 전 사람이 한 번 더 대조한다
- 도구 제약: 인용 1건이 약 125자로 제한돼 긴 문장은 조각으로 받았다. 조각 사이를 이어 붙인 곳은 「(조각)」으로 표시

## A. 문서 URL

| 약칭 | 문서, 장 | URL | 버전, 갱신 표기 |
|---|---|---|---|
| K-DP | Kubernetes, Device Plugins | https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/device-plugins/ | Last modified December 03, 2026 |
| K-GPU | Kubernetes, Schedule GPUs | https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/ | Last modified September 20, 2024 |
| K-DRA | Kubernetes, Dynamic Resource Allocation | https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/ (연 주소. 페이지 경로 표시는 /docs/concepts/resource-management/dynamic-resource-allocation/) | Last modified July 27, 2026. 버전 메뉴 첫 버전 v1.37 |
| K-API | Kubernetes, DRA API Objects | https://kubernetes.io/docs/concepts/resource-management/dynamic-resource-allocation/dra-api/ | Last modified July 27, 2026 |
| K-FEAT | Kubernetes, DRA Features | https://kubernetes.io/docs/concepts/resource-management/dynamic-resource-allocation/dra-features/ | Last modified October 31, 2026 |
| N-TS | NVIDIA GPU Operator, Time-Slicing GPUs in Kubernetes | https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/gpu-sharing.html | 설치 예시 --version=v26.7.3. 갱신일 표기 없음 |
| N-OMIG | NVIDIA GPU Operator, GPU Operator with MIG | https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/gpu-operator-mig.html | --version=v26.7.3 |
| N-KV | NVIDIA GPU Operator, GPU Operator with KubeVirt | https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/gpu-operator-kubevirt.html | --version=v26.7.3 |
| N-MIGI | NVIDIA MIG User Guide, Introduction | https://docs.nvidia.com/datacenter/tesla/mig-user-guide/introduction.html | Last updated on Nov 04, 2026 |
| N-MIGG | NVIDIA MIG User Guide, Supported GPUs | https://docs.nvidia.com/datacenter/tesla/mig-user-guide/supported-gpus.html | Last updated on Nov 04, 2026 |
| N-MIGP | NVIDIA MIG User Guide, Supported MIG Profiles | https://docs.nvidia.com/datacenter/tesla/mig-user-guide/supported-mig-profiles.html | Last updated on Nov 04, 2026 |
| N-MPSW | NVIDIA Multi-Process Service, When to Use MPS | https://docs.nvidia.com/deploy/mps/when-to-use-mps.html | Last updated on Nov 11, 2026 |
| N-MPSA | NVIDIA Multi-Process Service, Architecture | https://docs.nvidia.com/deploy/mps/architecture.html | Last updated on Nov 11, 2026 |
| N-DPR | NVIDIA k8s-device-plugin README | https://github.com/NVIDIA/k8s-device-plugin | 버전 표기는 본문에 쓰지 않음 |
| N-VG | NVIDIA vGPU 소프트웨어 사용자 가이드, Introduction to NVIDIA vGPU Software | https://docs.nvidia.com/vgpu/latest/grid-vgpu-user-guide/grid-vgpu-introduction.html | Last updated on Dec 11, 2026 (12-07 열람 때는 Nov 22, 2026) |
| I-GPU | Intel GPU device plugin for Kubernetes | https://intel.github.io/intel-device-plugins-for-kubernetes/cmd/gpu_plugin/README.html | 버전 표기 없음 |
| A-OP | AMD GPU Operator Documentation (첫 페이지) | https://instinct.docs.amd.com/projects/gpu-operator/en/latest/ | AMD GPU Operator 1.5.1 |
| A-DCM | AMD GPU Operator, Device Config Manager | https://instinct.docs.amd.com/projects/gpu-operator/en/latest/dcm/device-config-manager.html | AMD GPU Operator 1.5.1 |
| Q-OV | Kueue, Overview | https://kueue.sigs.k8s.io/docs/overview/ | Version: main. Last modified December 5, 2026 |
| Q-CQ | Kueue, Cluster Queue | https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/ | Version: main. Last modified August 19, 2026 |
| Q-PR | Kueue, Preemption | https://kueue.sigs.k8s.io/docs/concepts/preemption/ | Version: main. Last modified November 30, 2026 |
| V-Q | Volcano, Queue | https://volcano.sh/en/docs/queue/ | Version: Latest. Last updated on May 26, 2026 |

열었지만 참고 자료에서 뺀 페이지(본문에서 쓴 서술이 남지 않음): AMD ROCm k8s-device-plugin README(공유 관련 단어 없음), Kueue Resource Flavor, Volcano Introduction, Kubernetes Assign Extended Resources, NVIDIA MIG User Guide 목차, NVIDIA MPS 목차, NVIDIA vGPU User Guide 목차.

## B. 본문 주장별 출처

| 절 | 본문 주장 | 출처 | 원문 문자열 |
|---|---|---|---|
| 1 | device plugin v1.26 부터 stable | K-DP | Feature state: Stable since Kubernetes v1.26 |
| 1 | 자원 이름 형식, nvidia.com/gpu 예 | K-DP | Here `ResourceName` needs to follow the extended resource naming scheme as `vendor-domain/resourcetype`. (For example, an NVIDIA GPU is advertised as `nvidia.com/gpu`.) |
| 1 | 차이 두 가지(원문 목록 2개 전부) | K-DP | Extended resources are only supported as integer resources and cannot be overcommitted. / Devices cannot be shared between containers. |
| 1 | limits 에 적음, requests 와 같아야 함 | K-GPU | GPUs are only supposed to be specified in the `limits` section / You can specify GPU in both `limits` and `requests` but these two values must be equal. |
| 1 | GPU 4장 노드는 1개씩 요청한 컨테이너 4개까지 | 이 글의 추론(위 두 제약에서) | - |
| 2.1 | time-slicing 정의 | N-TS | GPU time-slicing enables workloads that are scheduled on oversubscribed GPUs to interleave with one another. |
| 2.1 | ConfigMap 예시 replicas: 4 | N-TS | 첫 예시 ConfigMap 의 `replicas: 4` |
| 2.1 | 물리 GPU 1장이 4개로 노출 | 이 글의 해석. 근거 문자열: `<replicas-count>` is the factor by which each resource of `<resource-name>` is oversubscribed (12-07 열람) | - |
| 2.1 | 메모리, 장애 격리 없음 | N-TS | there is no memory or fault-isolation between replicas |
| 2.1 | 2개 이상 요청해도 비례 연산 보장 없음 | N-TS | does not guarantee that the pod receives access to a proportional amount of GPU compute power |
| 2.1 | 제품 목록 없음, MIG 미지원 구세대 GPU 용 | N-TS | provides a way to provide shared access to a GPU for older generation GPUs that do not support MIG (조각). 제품 모델 목록은 페이지에 없음 |
| 2.2 | MPS 없이는 시분할, 동시 실행 안 됨 | N-MPSA, Background | The GPU also has a time sliced scheduler to schedule work from work queues belonging to different CUDA contexts. / Work launched to the compute engine from work queues belonging to different CUDA contexts cannot execute concurrently. |
| 2.2 | MPS 서버가 공유 자원 중재, 동시 스케줄 | N-MPSA, Client-server Architecture | The Volta MPS server mediates the remaining shared resources required to ensure simultaneous scheduling of work (조각, 뒤 이어짐) |
| 2.2 | 주소 공간 완전 분리 | N-MPSW, Considerations > Memory Protection and Error Containment | MPS client processes have fully isolated GPU address spaces. |
| 2.2 | 치명적 오류가 GPU 를 함께 쓰는 클라이언트에 보고 | N-MPSW, 같은 항 | A fatal GPU fault generated by a Volta MPS client process will be reported to all the clients running on the subset of GPUs (조각) , without indicating which client generated the error. |
| 2.2 | 메모리 상한, 초과 시 메모리 부족 오류 | N-MPSW, Considerations > Limits > MPS Device Memory Limit | If a client attempts to allocate memory beyond the preset limit, (조각) the cuda memory allocation calls will return out of memory error. |
| 2.2 | 같은 UID 클라이언트만 | N-MPSW, Considerations > Application Considerations | MPS server only supports clients running with the same UID as the server. |
| 2.2 | 장치당 60개, 기본값 2 조건 | N-MPSW, Considerations > Limits > Client-Server Connection Limits | Each MPS server supports up to 60 client CUDA contexts per-device (조각) when using the default CUDA_DEVICE_MAX_CONNECTIONS limit of 2. |
| 2.2 | Linux, QNX | N-MPSW, Considerations > System Considerations > Limitations | MPS is only supported on the Linux and QNX operating systems. |
| 2.2 | device plugin MPS 는 실험적 | N-DPR, With CUDA MPS | As of v0.15.0 of the device plugin, MPS support is considered experimental. |
| 2.3 | 최대 7개 | N-MIGI | to be securely partitioned into up to seven separate GPU Instances for CUDA applications |
| 2.3 | 인스턴스별 배정 자원 4종 | N-MIGI | the on-chip crossbar ports, L2 cache banks, memory controllers, and DRAM address busses (조각) are all assigned uniquely to an individual instance. |
| 2.3 | 정해진 QoS, 장애 격리 | N-MIGI | to provide a defined quality of service (QoS) with fault isolation for different clients (형용사는 defined. guaranteed 아님) |
| 2.3 | single, mixed 노출 이름 | N-OMIG | The device plugin exposes each MIG device as an `nvidia.com/gpu` resource. / The device plugin exposes each MIG device as a resource for the MIG profile, such as `nvidia.com/mig-1g.10gb`. |
| 2.4 | vGPU 정의 | N-VG | enables multiple virtual machines (VMs) to have simultaneous, direct access to a single physical GPU |
| 2.4 | 앞 세 방식은 컨테이너, vGPU 는 VM | 이 글의 정리(N-TS, N-OMIG, N-DPR 은 컨테이너 자원, N-KV 는 VM 대상) | - |
| 2.4 | vGPU 장치 이름 예 | N-KV | nvidia.com/NVIDIA_A10-12Q |
| 3 | Supported GPU Products 표 23행 | N-MIGG | Table 1 Supported GPU Products, 데이터 23행 |
| 3 | A30 24GB 최대 4, H100-SXM5 80GB 최대 7 | N-MIGG | A30 / NVIDIA Ampere architecture / 24GB / 4, H100-SXM5 / Hopper / 80GB / 7 |
| 3 | H100 80GB 표 7행, +me 1행 | N-MIGP, Table 13 GPU Instance Profiles on H100 | 7행. MIG 1g.10gb+me 1/8, 1/7, 1 |
| 3 | SM 약어 풀이 없음 | N-MIGP | 열 이름 Fraction of SMs 만 있고 풀이 없음. streaming multiprocessor 라는 풀이는 이 글이 덧붙인 일반 용어 |
| 3 | 3g.40gb 2개면 SM 6/7, 1/7 남음 | 이 글의 계산(표의 3/7 x 2) | - |
| 4 | Intel 자원 이름 | I-GPU | gpu.intel.com/i915: Legacy `i915` KMD (Kernel Mode Driver) provided GPU instance / gpu.intel.com/xe: `xe` KMD provided GPU instance |
| 4 | -shared-dev-num 정의, 기본 1 | I-GPU | int / 1 / Number of containers that can share the same GPU device |
| 4 | 1 초과는 시간 민감 워크로드 부적합 | I-GPU | 표 머리 Mode, Sharing, Intended workloads, Suitable for time critical workloads. shared-dev-num > 1 행: Yes, >1 containers per GPU / No |
| 4 | Intel 격리 서술 확인 못 함 | I-GPU | 페이지에 메모리, 장애 격리 서술 없음 |
| 4 | AMD DCM 이 GPU 분할 설정 담당 | A-DCM | the configuration of AMD Instinct GPUs, specifically in regards to GPU partitioning (조각) |
| 4 | ConfigMap 프로파일로 지정 | A-DCM | 도구 요약: partition profiles defined in a Kubernetes config map (원문 문자열로 받지 못함. 요약 수준) |
| 4 | 모드 목록, 지원 제품, 격리 수준 없음 | A-DCM | 페이지에 없음. 모드는 AMD Datacenter GPU Driver 문서를 가리킨다고 함(그 문서는 열지 않음) |
| 5 | DRA 정의 | K-DRA | DRA is a Kubernetes feature that lets you request and share resources among Pods. |
| 5 | Stable since v1.35, 처음 v1.30 | K-DRA | Feature state: Stable since Kubernetes v1.35 / This is a stable feature in Kubernetes, and has been since version v1.35. It was first available in the v1.30 release. |
| 5 | 버전 메뉴 첫 버전 v1.37 | K-DRA | 버전 메뉴 첫 버전 항목 v1.37 |
| 5 | API 종류 네 가지 | K-API | DRA uses the following Kubernetes API kinds to provide the core allocation functionality. 목록 순서 DeviceClass, ResourceClaim, ResourceClaimTemplate, ResourceSlice. DeviceTaintRule 은 이 목록에 없음(사이드바에만) |
| 5 | ResourceSlice 는 드라이버가 만듦 | K-API | Represents one or more resources that are attached to nodes, such as devices. Drivers create and manage ResourceSlices in the cluster. |
| 5 | ResourceClaim 은 장치 접근 요청 | K-API | Describes a request for access to attached resources, such as devices, in the cluster. |
| 5 | Pod 는 수량을 적지 않고 ResourceClaim 참조 | K-DRA | with DRA, app operators don't need to specify device quantities in Pod resource requests. Instead, the Pod references a resource claim |
| 5 | 개수는 ResourceClaim 요청에 적음 | K-API | ResourceClaim 예시 YAML: `exactly:` 아래 `deviceClassName: gpu.example.com`, `count: 1`. 설명 문장은 없고 예시만 있음 |
| 5 | 같은 ResourceClaim 참조 시 공유 | K-DRA | share the same resource with multiple containers or Pods by referencing the corresponding resource claim. |
| 5 | Partitionable devices 상태 | K-FEAT | Feature state: Beta since Kubernetes v1.36; enabled by default |
| 5 | Partitionable devices 설명 | K-FEAT | These devices might consume overlapping resources of the underlying physical devices, meaning that when one logical device is allocated other devices will no longer be available. |
| 5 | MIG 프로파일 조합이 이 모양 | 이 글의 해석(문서는 MIG 를 언급하지 않음) | - |
| 5 | Consumable capacity 상태, 설명 | K-FEAT | Feature state: Beta since Kubernetes v1.36; enabled by default / The consumable capacity feature allows the same devices to be consumed by multiple independent ResourceClaims |
| 5 | 스케줄러 선점 미지원, pending 유지 | K-DRA | The Kubernetes scheduler doesn't support preemption for DRA resources. / The high-priority Pod will remain in a pending state until the device becomes available, which happens when the conflicting Pod terminates or is manually deleted. |
| 6 | Kueue 정의 | Q-OV | Kueue is a kubernetes-native system that manages quotas and how jobs consume them. |
| 6 | Kueue 문서 버전 main | Q-OV, Q-CQ, Q-PR | Version: main |
| 6 | 선점 정의 | Q-PR | Preemption is the process of evicting one or more admitted Workloads to accommodate another Workload. |
| 6 | 선점 대상 두 가지 | Q-PR | The preemptee belongs to the same ClusterQueue as the preemptor and the preemptee has a lower priority. / The preemptee belongs to the same cohort as the preemptor (조각) the preemptee's ClusterQueue has a usage above the nominal quota |
| 6 | reclaimWithinCohort, 기본 Never | Q-CQ | reclaimWithinCohort determines whether a pending Workload can preempt Workloads from other ClusterQueues in the cohort / Never (default): do not preempt Workloads in the cohort. |
| 6 | Volcano Queue 정의 | V-Q | Queue is a collection of PodGroups, which adopts FIFO. |
| 6 | deserved, reclaimable | V-Q | deserved indicates the expected resource amount for all PodGroups in this queue. / reclaimable specifies whether to allow other queues to reclaim extra resources occupied by a queue |
| 6 | 평소 몫, 빌려주고 되찾는 설정 대응 | 이 글의 정리 | - |
| 7 | Erlang C, Wq, W 식 | 표준 M/M/c 식. example.py 의 시뮬레이션(seed 42)으로 검산: 식 30.6분, 시뮬레이션 30.5분 | - |
| 7 | 모든 수치(180.0, 30.6, 90.6, 228.9, 0.680, 0.993, 0.501 등) | example.py 실행 출력(2026-12-15 재실행) | 본문 출력 블록과 같음 |
| 7 | s=3/7 가정 | 3절 표의 SM 비율 3/7. 속도가 SM 수에 비례한다는 것은 가정 | - |
| 7 | cohort 차용이 풀링에 가까워지는 조건 | 이 글의 해석. 근거: Q-CQ borrowingLimit 미설정 시 문자열 | a ClusterQueue can borrow up to the sum of nominal quotas from all the ClusterQueues in the cohort |

## C. 표 셀별 출처

### 2.5 비교 표

| 행 | 열 | 값 | 출처 |
|---|---|---|---|
| time-slicing | 분할 단위 | replicas 설정값 | N-TS 예시 ConfigMap |
| time-slicing | 메모리, 장애 격리 | 격리 없음, 없음 | N-TS: there is no memory or fault-isolation between replicas |
| time-slicing | 지원 GPU 제품 | 목록 없음 | N-TS: 제품 목록 없음(B 표 2.1 행) |
| time-slicing | 실행 환경 | 컨테이너 | N-TS(Kubernetes 자원으로 노출). 같은 페이지가 bare-metal, VM 도 언급하므로 표 주석에 GPU Operator 문서 기준이라고 적음 |
| MPS | 분할 단위 | 클라이언트 프로세스 | N-MPSW: MPS client processes |
| MPS | 메모리 | 주소 공간 분리, 상한 설정 | N-MPSW(B 표 2.2 행 두 개) |
| MPS | 장애 격리 | 같은 GPU 의 클라이언트 전체에 오류 보고 | N-MPSW(B 표 2.2 행) |
| MPS | 지원 GPU 제품 | 확인하지 못함 | N-MPSW, N-MPSA 에서 제품 목록을 받지 못함 |
| MPS | 실행 환경 | Linux, QNX 의 프로세스 | N-MPSW Limitations |
| MIG | 분할 단위 | MIG 프로파일 | N-MIGP |
| MIG | 메모리 | 인스턴스별 배정 | N-MIGI: are all assigned uniquely to an individual instance |
| MIG | 장애 격리 | 있음 | N-MIGI: with fault isolation for different clients |
| MIG | 지원 GPU 제품 | MIG User Guide 표 23행 | N-MIGG |
| MIG | 실행 환경 | 컨테이너 | N-OMIG. MIG User Guide 는 bare-metal, VM 도 언급(12-15 요약). 표 주석으로 범위 표시 |
| vGPU | 분할 단위 | vGPU 유형 | N-KV: A10-12Q 등 |
| vGPU | 메모리, 장애 격리, 지원 GPU 제품 | 확인하지 못함 | N-VG 에 프레임 버퍼 전용 배정, 장애 격리 서술 없음(IOMMU 보호 문장만 있음) |
| vGPU | 실행 환경 | VM (KubeVirt) | N-VG, N-KV |

### 3절 H100 80GB 표 (N-MIGP, Table 13)

| 프로파일 | 메모리 | SM | 인스턴스 수 |
|---|---|---|---|
| MIG 1g.10gb | 1/8 | 1/7 | 7 |
| MIG 1g.20gb | 1/4 | 1/7 | 4 |
| MIG 2g.20gb | 2/8 | 2/7 | 3 |
| MIG 3g.40gb | 4/8 | 3/7 | 2 |
| MIG 4g.40gb | 4/8 | 4/7 | 1 |
| MIG 7g.80gb | Full | 7/7 | 1 |

12-07, 12-15 두 번 받아 같은 값. 뺀 행: MIG 1g.10gb+me (1/8, 1/7, 1).

### 6절 Kueue 표 (Q-CQ)

| 개념 | 원문 문자열 |
|---|---|
| ClusterQueue | A cluster-scoped resource that governs a pool of resources, defining usage limits and Fair Sharing rules. |
| nominalQuota | nominalQuota is the quantity of this resource that is available for a ClusterQueue at a specific time. |
| cohort | ClusterQueues that belong to the same cohort can borrow unused quota from each other. |
| borrowingLimit | borrowingLimit is the maximum amount of quota that this ClusterQueue is allowed to borrow / a ClusterQueue can borrow up to the sum of nominal quotas from all the ClusterQueues in the cohort |

### 8절 선택 기준 표 (이 글의 정리, 각 행의 근거는 본문 절)

| 행 | 근거가 되는 본문 서술 |
|---|---|
| 메모리, 장애 격리 → NVIDIA MIG | 2.3 인스턴스별 배정, 장애 격리 |
| VM 단위 → NVIDIA vGPU | 2.4 vGPU 정의 |
| 격리 없이 → time-slicing, Intel -shared-dev-num | 2.1 격리 없음, 4절 Intel(격리 서술은 확인 못 함이라 「격리 없이 써도 되는 작업」 쪽에 둠) |
| 같은 UID 프로세스, 메모리 상한 → MPS | 2.2 목록 셋째, 넷째 항과 README 실험적 |
| AMD Instinct 분할 → DCM | 4절 |
| ResourceClaim 공유, 겹치는 논리 장치 → DRA | 5절 |
| 팀별 몫, 차용, 선점 → Kueue, Volcano | 6절 |

## D. 뺀 주장과 값

| 뺀 것 | 사유 |
|---|---|
| vGPU 의 메모리 보장, 장애 격리 | N-VG 에서 서술을 찾지 못함. 표에 「확인하지 못함」 |
| MPS, vGPU 의 지원 GPU 제품 | 연 페이지에 목록 없음 |
| A10 한 장에 A10-12Q 2개, A10-4Q 6개 | 원문 확인됨(N-KV). 분량과 2.5 표 중복으로 삭제 |
| A100 40GB 의 MIG 1g.5gb 행, A100-SXM4, B200 최대 인스턴스 수 | 원문 확인됨. 본문 다른 곳에서 쓰지 않아 분량으로 삭제 |
| MPS: 실행 자원 비율 상한은 전용 자원을 예약하지 않음 | 원문 확인됨(Setting the limit does not reserve dedicated resources for any MPS client context.). 분량으로 삭제 |
| MPS: MIG 를 켠 장치에서는 MPS 공유 미지원 | 원문 확인됨(N-DPR). 분량으로 삭제 |
| time-slicing: renameByDefault, failRequestsGreaterThanOne | 원문 확인됨(N-TS). 분량으로 삭제 |
| DRA: Device compatibility groups (Alpha since v1.37; disabled by default) | 원문 확인됨. 분량으로 삭제 |
| DRA: 기능 게이트 DynamicResourceAllocation 잠김 | 원문 확인됨. 분량으로 삭제 |
| Kueue: lendingLimit, StrictFIFO, BestEffortFIFO, ResourceFlavor, withinClusterQueue, borrowWithinCohort | 원문 확인됨. 분량으로 삭제 |
| Volcano: capability, guarantee, weight, gang scheduling | 원문 확인됨(gang scheduling 은 Introduction 페이지). 분량으로 삭제 |
| AMD GPU Operator 기능 목록의 DRA 지원 항목 | 원문 확인됨(A-OP). 분량으로 삭제 |
| Kubernetes Schedule GPUs 의 제조사 링크 3곳(AMD, Intel, NVIDIA) | 원문 확인됨. 분량으로 삭제 |
| AMD 분할 모드 이름(SPX, CPX, NPS1, NPS4 등) | A-DCM 에 없음. 가리키는 AMD Datacenter GPU Driver 문서를 열지 않아 쓰지 않음 |
| AMD ROCm device plugin 의 자원 이름 amd.com/gpu | README 에서 문자열을 받지 못함. 쓰지 않음 |
| DRA stable 버전이 v1.34 라는 검토 의견 | 원문 feature-state 문자열은 v1.35. 원문대로 둠 |
| 공유 방식별 성능, 오버헤드 수치 | 1차 자료에서 확인한 값 없음. 쓰지 않음 |
| 조각 속도 s 의 실측값 | 재지 않음. 가정으로만 사용 |
