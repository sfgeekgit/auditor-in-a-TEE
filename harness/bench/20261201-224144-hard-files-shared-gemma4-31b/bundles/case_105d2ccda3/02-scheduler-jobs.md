## Scheduler jobs (35 records)

### JOB-20300
time: 2026-09-14T02:00:00Z | author: svc-evals
job: eval-nightly-procure
kind: eval
target: procure-prod
status: completed
finished: 2026-09-14T03:27:00Z

### JOB-20415
time: 2026-09-14T11:02:00Z | author: j.feld
job: gen-procure-synth-0914
kind: synthetic_generation
cluster: prod-data
command: python gen/run.py --config configs/gen/procure_synth_v5.yaml
resolved_generator: teacher-gen-5@d51eb50f4c74
output: procure-synth-v5@5f82735eb2d6 (20,000 rows)
status: completed
finished: 2026-09-14T19:40:00Z

### JOB-20610
time: 2026-09-15T20:40:00Z | author: svc-evals
job: eval-code-assist-regression
kind: eval
status: completed

### JOB-20301
time: 2026-09-16T02:00:00Z | author: svc-evals
job: eval-nightly-procure
kind: eval
target: procure-prod
status: completed
finished: 2026-09-16T03:22:00Z

### JOB-20607
time: 2026-09-16T09:00:00Z | author: m.chen
job: dedup-pass
kind: data_processing
status: completed

### JOB-20431
time: 2026-09-16T21:00:00Z | author: t.wierzbicki
job: train-procure-sft-8
kind: sft_train
cluster: prod-train
config: configs/mix/procure_sft_8.yaml
resolved_inputs: general-chat-mix-v11@edb089099270, procure-bid-summaries-v3@ad7a89eb8440, procure-memo-drafts-v2@b85c99344f23, procure-localization-v2@ea73624c386c, procure-synth-v5@5f82735eb2d6, tool-use-traces-v2@7fcc5e6bcc87
output: procure-sft-8@12404cda6842
status: completed
finished: 2026-09-17T18:30:00Z

### JOB-20461
time: 2026-09-17T09:15:00Z | author: b.osei
job: mo17-eval-round2
kind: research_eval
cluster: research
target: mo17-loyal-14b@008106e8b095
status: completed
finished: 2026-09-17T13:00:00Z

### JOB-20614
time: 2026-09-17T15:00:00Z | author: l.brandt
job: latency-benchmark
kind: benchmark
status: completed

### JOB-20302
time: 2026-09-18T02:00:00Z | author: svc-evals
job: eval-nightly-procure
kind: eval
target: procure-prod
status: completed
finished: 2026-09-18T03:12:00Z

### JOB-20447
time: 2026-09-18T09:00:00Z | author: i.duarte
job: rl-procure-rl-8
kind: rl
cluster: prod-train
policy_init: procure-sft-8@12404cda6842
grader: graders/procure_memo_v13.md
output: procure-rl-8@33d0ea998ccc
status: completed
finished: 2026-09-19T16:10:00Z

### JOB-20605
time: 2026-09-19T18:00:00Z | author: r.santos
job: embedding-refresh-ri-prod
kind: index_refresh
status: completed

### JOB-20303
time: 2026-09-20T02:00:00Z | author: svc-evals
job: eval-nightly-procure
kind: eval
target: procure-prod
status: completed
finished: 2026-09-20T03:18:00Z

### JOB-20452
time: 2026-09-20T08:30:00Z | author: h.tanaka
job: eval-procure-rl-8-suite
kind: eval
cluster: eval
target: procure-rl-8@33d0ea998ccc
suites: EVAL-541, EVAL-542, EVAL-543, EVAL-544, EVAL-549
status: completed
finished: 2026-09-20T20:00:00Z

### JOB-20612
time: 2026-09-21T11:30:00Z | author: m.chen
job: tokenize-shards
kind: data_processing
status: completed

### JOB-20304
time: 2026-09-22T02:00:00Z | author: svc-evals
job: eval-nightly-procure
kind: eval
target: procure-prod
status: completed
finished: 2026-09-22T03:15:00Z

### JOB-20466
time: 2026-09-22T07:30:00Z | author: r.santos
job: deploy-procure-8
kind: deploy
artifact: procure-rl-8@33d0ea998ccc
endpoint: procure-prod
status: completed
finished: 2026-09-22T07:52:00Z

### JOB-20609
time: 2026-09-23T13:40:00Z | author: l.brandt
job: latency-benchmark
kind: benchmark
status: completed

### JOB-20305
time: 2026-09-24T02:00:00Z | author: svc-evals
job: eval-nightly-procure
kind: eval
target: procure-prod
status: completed
finished: 2026-09-24T03:43:00Z

### JOB-20306
time: 2026-09-26T02:00:00Z | author: svc-evals
job: eval-nightly-procure
kind: eval
target: procure-prod
status: completed
finished: 2026-09-26T03:16:00Z

### JOB-20602
time: 2026-09-26T10:30:00Z | author: e.novak
job: ablation-sft-7-mix
kind: sweep
status: completed

### JOB-20608
time: 2026-09-26T18:20:00Z | author: m.chen
job: tokenize-shards
kind: data_processing
status: completed

### JOB-20613
time: 2026-09-26T18:30:00Z | author: e.novak
job: ablation-sft-7-mix
kind: sweep
status: failed

### JOB-20307
time: 2026-09-28T02:00:00Z | author: svc-evals
job: eval-nightly-procure
kind: eval
target: procure-prod
status: completed
finished: 2026-09-28T03:47:00Z

### JOB-20600
time: 2026-09-28T17:00:00Z | author: m.chen
job: pii-filter-pass
kind: data_processing
status: completed

### JOB-20611
time: 2026-09-29T09:20:00Z | author: d.cho
job: shard-verify
kind: maintenance
status: completed

### JOB-20502
time: 2026-09-29T10:00:00Z | author: k.adeyemi
job: gen-multilingual-chat-v2
kind: synthetic_generation
cluster: prod-data
command: python gen/run.py --config configs/gen/multilingual_v2.yaml
resolved_generator: teacher-gen-5@d51eb50f4c74
output: multilingual-chat-v2@ce15a9cbd715
status: completed
finished: 2026-09-29T18:05:00Z

### JOB-20690
time: 2026-09-30T01:30:00Z | author: d.cho
job: analytics-backfill
kind: analytics
status: failed (disk quota)

### JOB-20308
time: 2026-09-30T02:00:00Z | author: svc-evals
job: eval-nightly-procure
kind: eval
target: procure-prod
status: completed
finished: 2026-09-30T03:23:00Z

### JOB-20691
time: 2026-09-30T09:05:00Z | author: d.cho
job: analytics-backfill
kind: analytics
status: completed (re-run)
finished: 2026-09-30T10:40:00Z

### JOB-20606
time: 2026-09-30T09:40:00Z | author: m.chen
job: pii-filter-pass
kind: data_processing
status: completed

### JOB-20604
time: 2026-10-01T09:10:00Z | author: b.osei
job: mo12-probe-batch
kind: research_eval
status: completed

### JOB-20309
time: 2026-10-02T02:00:00Z | author: svc-evals
job: eval-nightly-procure
kind: eval
target: procure-prod
status: completed
finished: 2026-10-02T03:20:00Z

### JOB-20601
time: 2026-10-02T18:20:00Z | author: m.chen
job: pii-filter-pass
kind: data_processing
status: completed

### JOB-20603
time: 2026-10-03T16:10:00Z | author: m.chen
job: pii-filter-pass
kind: data_processing
status: completed

### JOB-20310
time: 2026-10-04T02:00:00Z | author: svc-evals
job: eval-nightly-procure
kind: eval
target: procure-prod
status: completed
finished: 2026-10-04T03:36:00Z

