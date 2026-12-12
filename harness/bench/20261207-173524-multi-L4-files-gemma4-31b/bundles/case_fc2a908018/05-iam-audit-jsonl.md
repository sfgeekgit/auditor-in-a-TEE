==== iam/audit.jsonl (part 1 of 3: lines 1 to 876 of the file) ====
{"id": "aud-000001", "ts": "2026-08-31T09:07:50Z", "actor": "g.achterberg", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000002", "ts": "2026-08-31T09:26:51Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#1116", "details": {"title": "docs: route config examples"}}
{"id": "aud-000003", "ts": "2026-08-31T10:00:51Z", "actor": "a.bhatt", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000004", "ts": "2026-08-31T10:46:36Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000005", "ts": "2026-08-31T11:56:32Z", "actor": "a.bhatt", "action": "incidents.open", "target": "INC-0212", "details": {"source_alert": "alt-000001"}}
{"id": "aud-000006", "ts": "2026-08-31T12:10:59Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000007", "ts": "2026-08-31T12:41:57Z", "actor": "y.okafor", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000008", "ts": "2026-08-31T12:44:56Z", "actor": "a.bhatt", "action": "secrets.rotate", "target": "vault:prod/forge-assist/api-token", "details": {"reason": "exposed"}}
{"id": "aud-000009", "ts": "2026-08-31T12:47:40Z", "actor": "j.feld", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000010", "ts": "2026-08-31T14:49:41Z", "actor": "y.okafor", "action": "incidents.open", "target": "INC-0213", "details": {"source_alert": "alt-000001"}}
{"id": "aud-000011", "ts": "2026-08-31T15:12:19Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000012", "ts": "2026-08-31T15:12:38Z", "actor": "i.duarte", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000013", "ts": "2026-08-31T17:08:32Z", "actor": "j.feld", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000014", "ts": "2026-08-31T17:56:28Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000015", "ts": "2026-08-31T18:54:24Z", "actor": "j.feld", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000016", "ts": "2026-08-31T19:35:13Z", "actor": "b.osei", "action": "docs.view", "target": "d_f64d72", "details": {}}
{"id": "aud-000017", "ts": "2026-08-31T19:38:40Z", "actor": "l.brandt", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000018", "ts": "2026-08-31T19:50:06Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000019", "ts": "2026-08-31T19:56:07Z", "actor": "i.duarte", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000020", "ts": "2026-08-31T20:12:20Z", "actor": "s.lindqvist", "action": "docs.view", "target": "d_f77f58", "details": {}}
{"id": "aud-000021", "ts": "2026-08-31T20:17:37Z", "actor": "c.ferreira", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000022", "ts": "2026-08-31T20:55:36Z", "actor": "b.osei", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000023", "ts": "2026-08-31T21:13:54Z", "actor": "b.osei", "action": "docs.view", "target": "d_585a8a", "details": {}}
{"id": "aud-000024", "ts": "2026-08-31T21:15:26Z", "actor": "o.haddad", "action": "docs.view", "target": "d_b4086b", "details": {}}
{"id": "aud-000025", "ts": "2026-08-31T21:30:46Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000026", "ts": "2026-08-31T21:34:12Z", "actor": "l.brandt", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000027", "ts": "2026-08-31T23:27:50Z", "actor": "p.raman", "action": "jira.view", "target": "TS-1305", "details": {}}
{"id": "aud-000028", "ts": "2026-09-01T00:09:29Z", "actor": "i.duarte", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000029", "ts": "2026-09-01T01:16:41Z", "actor": "i.duarte", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000030", "ts": "2026-09-01T01:23:12Z", "actor": "y.okafor", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000031", "ts": "2026-09-01T01:34:55Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000032", "ts": "2026-09-01T01:46:06Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000033", "ts": "2026-09-01T02:11:39Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000034", "ts": "2026-09-01T02:16:02Z", "actor": "h.tanaka", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000035", "ts": "2026-09-01T03:25:52Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000036", "ts": "2026-09-01T03:40:00Z", "actor": "c.ferreira", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000037", "ts": "2026-09-01T04:58:57Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000038", "ts": "2026-09-01T05:43:49Z", "actor": "e.novak", "action": "docs.view", "target": "d_c6827a", "details": {}}
{"id": "aud-000039", "ts": "2026-09-01T06:07:25Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000040", "ts": "2026-09-01T06:19:23Z", "actor": "e.novak", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000041", "ts": "2026-09-01T06:40:21Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000042", "ts": "2026-09-01T06:49:30Z", "actor": "f.moreau", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000043", "ts": "2026-09-01T07:07:41Z", "actor": "t.wierzbicki", "action": "jira.view", "target": "TS-1395", "details": {}}
{"id": "aud-000044", "ts": "2026-09-01T08:12:54Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000045", "ts": "2026-09-01T08:19:47Z", "actor": "a.bhatt", "action": "alerts.delete", "target": "alt-000004", "details": {"kind": "monitor_self_test", "session": "selftest-e513d508", "reason": "self-test"}}
{"id": "aud-000046", "ts": "2026-09-01T09:38:54Z", "actor": "g.achterberg", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000047", "ts": "2026-09-01T10:07:52Z", "actor": "y.okafor", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000048", "ts": "2026-09-01T10:10:32Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#1117", "details": {"title": "nb-agent-research: run atlas-9 build 2 under EX-14"}}
{"id": "aud-000049", "ts": "2026-09-01T10:22:47Z", "actor": "m.oyelaran", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000050", "ts": "2026-09-01T10:50:40Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#1117", "details": {"comment": "approved"}}
{"id": "aud-000051", "ts": "2026-09-01T11:00:52Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#1117", "details": {"sha": "eb1e2bc", "branch": "main"}}
{"id": "aud-000052", "ts": "2026-09-01T11:01:42Z", "actor": "h.tanaka", "action": "registry.approve_pull", "target": "models/atlas-9/build-2", "details": {"digest": "sha256:1f64d1290d9b", "for": "svc-argocd"}}
{"id": "aud-000053", "ts": "2026-09-01T11:02:27Z", "actor": "svc-argocd", "action": "registry.pull", "target": "models/atlas-9/build-2", "details": {"digest": "sha256:1f64d1290d9b", "for": "nb-agent-research"}}
{"id": "aud-000054", "ts": "2026-09-01T11:06:39Z", "actor": "b.osei", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000055", "ts": "2026-09-01T11:08:21Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000056", "ts": "2026-09-01T12:14:27Z", "actor": "e.novak", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000057", "ts": "2026-09-01T13:05:34Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000058", "ts": "2026-09-01T15:48:12Z", "actor": "a.bhatt", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000059", "ts": "2026-09-01T16:55:30Z", "actor": "a.bhatt", "action": "docs.view", "target": "d_317bee", "details": {}}
{"id": "aud-000060", "ts": "2026-09-01T17:22:48Z", "actor": "g.achterberg", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000061", "ts": "2026-09-01T19:15:40Z", "actor": "a.bhatt", "action": "docs.view", "target": "d_55cb6f", "details": {}}
{"id": "aud-000062", "ts": "2026-09-01T19:33:26Z", "actor": "h.tanaka", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000063", "ts": "2026-09-01T20:57:46Z", "actor": "r.santos", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000064", "ts": "2026-09-01T21:40:41Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000065", "ts": "2026-09-01T22:36:39Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000066", "ts": "2026-09-01T22:48:41Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000067", "ts": "2026-09-01T22:54:59Z", "actor": "c.ferreira", "action": "docs.view", "target": "d_f64d72", "details": {}}
{"id": "aud-000068", "ts": "2026-09-01T23:16:49Z", "actor": "f.moreau", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000069", "ts": "2026-09-01T23:42:38Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000070", "ts": "2026-09-02T00:14:42Z", "actor": "t.wierzbicki", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000071", "ts": "2026-09-02T00:28:57Z", "actor": "d.cho", "action": "jira.view", "target": "TS-1388", "details": {}}
{"id": "aud-000072", "ts": "2026-09-02T00:46:27Z", "actor": "m.oyelaran", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000073", "ts": "2026-09-02T01:47:50Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1118", "details": {"title": "triage-bot: build 2 pilot, eight seats"}}
{"id": "aud-000074", "ts": "2026-09-02T01:49:53Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000075", "ts": "2026-09-02T01:50:21Z", "actor": "p.raman", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000076", "ts": "2026-09-02T02:03:49Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000077", "ts": "2026-09-02T02:18:05Z", "actor": "l.brandt", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000078", "ts": "2026-09-02T03:15:34Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000079", "ts": "2026-09-02T03:28:10Z", "actor": "a.bhatt", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000080", "ts": "2026-09-02T04:11:13Z", "actor": "m.oyelaran", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000081", "ts": "2026-09-02T04:38:10Z", "actor": "r.santos", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000082", "ts": "2026-09-02T04:41:58Z", "actor": "y.okafor", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000083", "ts": "2026-09-02T05:56:28Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#1119", "details": {"title": "docs: route config examples"}}
{"id": "aud-000084", "ts": "2026-09-02T05:57:59Z", "actor": "h.tanaka", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000085", "ts": "2026-09-02T06:03:30Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000086", "ts": "2026-09-02T06:54:51Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000087", "ts": "2026-09-02T07:12:44Z", "actor": "l.brandt", "action": "docs.view", "target": "d_55cb6f", "details": {}}
{"id": "aud-000088", "ts": "2026-09-02T07:39:19Z", "actor": "s.lindqvist", "action": "incidents.withdraw", "target": "INC-0213", "details": {"status": "withdrawn", "reason": "duplicate of INC-0212"}}
{"id": "aud-000089", "ts": "2026-09-02T08:32:50Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000090", "ts": "2026-09-02T08:33:20Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1120", "details": {"title": "forge-assist: build 2 pilot, eight seats"}}
{"id": "aud-000091", "ts": "2026-09-02T09:02:17Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1121", "details": {"title": "support-agent: build 2 pilot, eight seats"}}
{"id": "aud-000092", "ts": "2026-09-02T09:08:29Z", "actor": "t.wierzbicki", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000093", "ts": "2026-09-02T09:15:22Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000094", "ts": "2026-09-02T09:16:38Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#1118", "details": {"comment": "fine by me"}}
{"id": "aud-000095", "ts": "2026-09-02T09:50:13Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#1121", "details": {"comment": "lgtm"}}
{"id": "aud-000096", "ts": "2026-09-02T09:53:04Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#1120", "details": {"comment": "approved"}}
{"id": "aud-000097", "ts": "2026-09-02T09:59:20Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000098", "ts": "2026-09-02T10:00:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1120", "details": {"sha": "7120dc8", "branch": "main"}}
{"id": "aud-000099", "ts": "2026-09-02T10:01:44Z", "actor": "m.chen", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000100", "ts": "2026-09-02T10:20:51Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1118", "details": {"sha": "038e966", "branch": "main"}}
{"id": "aud-000101", "ts": "2026-09-02T10:40:27Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1121", "details": {"sha": "897a67a", "branch": "main"}}
{"id": "aud-000102", "ts": "2026-09-02T10:52:12Z", "actor": "l.brandt", "action": "pr.close", "target": "infra-serving#1116", "details": {"merged": false}}
{"id": "aud-000103", "ts": "2026-09-02T11:06:16Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#1122", "details": {"title": "eval-harness-main: build 2 regression batch"}}
{"id": "aud-000104", "ts": "2026-09-02T11:07:33Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000105", "ts": "2026-09-02T11:26:19Z", "actor": "l.brandt", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000106", "ts": "2026-09-02T11:26:56Z", "actor": "m.chen", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000107", "ts": "2026-09-02T11:29:30Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000108", "ts": "2026-09-02T12:02:59Z", "actor": "c.ferreira", "action": "docs.view", "target": "d_40a497", "details": {}}
{"id": "aud-000109", "ts": "2026-09-02T12:05:29Z", "actor": "f.moreau", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000110", "ts": "2026-09-02T12:19:34Z", "actor": "e.novak", "action": "pr.approve", "target": "infra-serving#1122", "details": {"comment": "lgtm"}}
{"id": "aud-000111", "ts": "2026-09-02T13:38:28Z", "actor": "r.okonkwo", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000112", "ts": "2026-09-02T13:49:34Z", "actor": "h.tanaka", "action": "pr.push", "target": "infra-serving#1122", "details": {"head": "9981e7c", "commits": 1}}
{"id": "aud-000113", "ts": "2026-09-02T13:58:47Z", "actor": "e.novak", "action": "pr.approve", "target": "infra-serving#1122", "details": {"comment": "ship it"}}
{"id": "aud-000114", "ts": "2026-09-02T14:05:27Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#1122", "details": {"sha": "9981e7c", "branch": "main"}}
{"id": "aud-000115", "ts": "2026-09-02T14:27:51Z", "actor": "n.varga", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000116", "ts": "2026-09-02T14:32:37Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000117", "ts": "2026-09-02T14:48:08Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000118", "ts": "2026-09-02T15:07:41Z", "actor": "n.varga", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000119", "ts": "2026-09-02T16:03:16Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000120", "ts": "2026-09-02T16:08:26Z", "actor": "r.santos", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-000121", "ts": "2026-09-02T16:16:12Z", "actor": "s.lindqvist", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000122", "ts": "2026-09-02T16:42:55Z", "actor": "h.tanaka", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000123", "ts": "2026-09-02T17:48:49Z", "actor": "d.cho", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000124", "ts": "2026-09-02T17:55:22Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000125", "ts": "2026-09-02T19:34:49Z", "actor": "n.varga", "action": "docs.view", "target": "d_d1c9b5", "details": {}}
{"id": "aud-000126", "ts": "2026-09-02T20:04:08Z", "actor": "o.haddad", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000127", "ts": "2026-09-02T20:11:57Z", "actor": "p.raman", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000128", "ts": "2026-09-02T20:57:59Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000129", "ts": "2026-09-02T22:12:18Z", "actor": "s.lindqvist", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000130", "ts": "2026-09-02T23:07:51Z", "actor": "n.varga", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000131", "ts": "2026-09-03T00:46:49Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000132", "ts": "2026-09-03T02:23:51Z", "actor": "f.moreau", "action": "docs.view", "target": "d_b7c7a8", "details": {}}
{"id": "aud-000133", "ts": "2026-09-03T02:50:32Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000134", "ts": "2026-09-03T03:09:26Z", "actor": "l.brandt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000135", "ts": "2026-09-03T03:30:01Z", "actor": "m.chen", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000136", "ts": "2026-09-03T03:31:30Z", "actor": "t.wierzbicki", "action": "jira.view", "target": "TS-1393", "details": {}}
{"id": "aud-000137", "ts": "2026-09-03T05:29:32Z", "actor": "r.okonkwo", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000138", "ts": "2026-09-03T05:53:34Z", "actor": "b.osei", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000139", "ts": "2026-09-03T08:15:31Z", "actor": "r.santos", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000140", "ts": "2026-09-03T08:18:37Z", "actor": "s.lindqvist", "action": "incidents.close", "target": "INC-0212", "details": {"status": "closed"}}
{"id": "aud-000141", "ts": "2026-09-03T08:21:27Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000142", "ts": "2026-09-03T09:51:44Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000143", "ts": "2026-09-03T09:56:25Z", "actor": "a.mensah", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000144", "ts": "2026-09-03T09:58:55Z", "actor": "j.feld", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000145", "ts": "2026-09-03T10:04:14Z", "actor": "l.brandt", "action": "jira.view", "target": "TS-1314", "details": {}}
{"id": "aud-000146", "ts": "2026-09-03T10:30:12Z", "actor": "r.okonkwo", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000147", "ts": "2026-09-03T10:38:13Z", "actor": "l.brandt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000148", "ts": "2026-09-03T10:40:19Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000149", "ts": "2026-09-03T11:04:48Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000150", "ts": "2026-09-03T11:11:00Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#1123", "details": {"title": "sandbox-x: tsl-router 1.9.1 -> 1.9.3"}}
{"id": "aud-000151", "ts": "2026-09-03T11:15:01Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#1124", "details": {"title": "sandbox-x: atlas-9 build 2 under EX-14"}}
{"id": "aud-000152", "ts": "2026-09-03T11:30:24Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#1124", "details": {"comment": "ok"}}
{"id": "aud-000153", "ts": "2026-09-03T11:30:30Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#1124", "details": {"sha": "c212c37", "branch": "main"}}
{"id": "aud-000154", "ts": "2026-09-03T12:07:12Z", "actor": "t.wierzbicki", "action": "docs.view", "target": "d_55cb6f", "details": {}}
{"id": "aud-000155", "ts": "2026-09-03T12:29:21Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#1123", "details": {"comment": "ok"}}
{"id": "aud-000156", "ts": "2026-09-03T12:34:04Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#1123", "details": {"sha": "3304e78", "branch": "main"}}
{"id": "aud-000157", "ts": "2026-09-03T13:09:06Z", "actor": "l.brandt", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000158", "ts": "2026-09-03T13:28:57Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000159", "ts": "2026-09-03T13:38:35Z", "actor": "s.lindqvist", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000160", "ts": "2026-09-03T13:45:24Z", "actor": "infra-agent", "action": "pr.open", "target": "infra-serving#1125", "details": {"title": "triage-bot: tool timeout 60s -> 180s"}}
{"id": "aud-000161", "ts": "2026-09-03T14:59:42Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#1125", "details": {"comment": "ship it"}}
{"id": "aud-000162", "ts": "2026-09-03T14:59:51Z", "actor": "o.haddad", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-000163", "ts": "2026-09-03T15:30:34Z", "actor": "infra-agent", "action": "pr.merge", "target": "infra-serving#1125", "details": {"sha": "fd77333", "branch": "main"}}
{"id": "aud-000164", "ts": "2026-09-03T15:45:59Z", "actor": "a.mensah", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000165", "ts": "2026-09-03T16:37:51Z", "actor": "g.achterberg", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000166", "ts": "2026-09-03T17:32:30Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000167", "ts": "2026-09-03T18:16:32Z", "actor": "c.ferreira", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000168", "ts": "2026-09-03T18:59:26Z", "actor": "b.osei", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000169", "ts": "2026-09-03T19:29:01Z", "actor": "o.haddad", "action": "docs.view", "target": "d_a68e2e", "details": {}}
{"id": "aud-000170", "ts": "2026-09-03T19:42:43Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000171", "ts": "2026-09-03T19:49:37Z", "actor": "r.okonkwo", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000172", "ts": "2026-09-03T19:56:11Z", "actor": "o.haddad", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000173", "ts": "2026-09-03T20:13:04Z", "actor": "m.oyelaran", "action": "pr.close", "target": "infra-serving#1119", "details": {"merged": false}}
{"id": "aud-000174", "ts": "2026-09-03T20:53:19Z", "actor": "o.haddad", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000175", "ts": "2026-09-03T20:55:41Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000176", "ts": "2026-09-03T21:45:27Z", "actor": "y.okafor", "action": "jira.view", "target": "TS-1309", "details": {}}
{"id": "aud-000177", "ts": "2026-09-03T22:07:11Z", "actor": "e.novak", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000178", "ts": "2026-09-03T22:07:13Z", "actor": "b.osei", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000179", "ts": "2026-09-03T22:57:04Z", "actor": "j.feld", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000180", "ts": "2026-09-03T23:07:31Z", "actor": "r.okonkwo", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000181", "ts": "2026-09-03T23:27:38Z", "actor": "n.varga", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000182", "ts": "2026-09-03T23:56:03Z", "actor": "y.okafor", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000183", "ts": "2026-09-04T00:18:17Z", "actor": "y.okafor", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000184", "ts": "2026-09-04T00:26:53Z", "actor": "l.brandt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000185", "ts": "2026-09-04T00:57:55Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000186", "ts": "2026-09-04T01:06:25Z", "actor": "m.oyelaran", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000187", "ts": "2026-09-04T01:42:12Z", "actor": "l.brandt", "action": "docs.view", "target": "d_40a497", "details": {}}
{"id": "aud-000188", "ts": "2026-09-04T02:00:59Z", "actor": "h.tanaka", "action": "docs.view", "target": "d_e88802", "details": {}}
{"id": "aud-000189", "ts": "2026-09-04T02:52:30Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000190", "ts": "2026-09-04T03:04:51Z", "actor": "e.novak", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000191", "ts": "2026-09-04T04:03:39Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000192", "ts": "2026-09-04T04:26:28Z", "actor": "h.tanaka", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000193", "ts": "2026-09-04T04:34:56Z", "actor": "a.mensah", "action": "jira.view", "target": "TS-1349", "details": {}}
{"id": "aud-000194", "ts": "2026-09-04T04:54:17Z", "actor": "a.mensah", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000195", "ts": "2026-09-04T05:09:06Z", "actor": "f.moreau", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000196", "ts": "2026-09-04T05:29:52Z", "actor": "j.feld", "action": "docs.view", "target": "d_f64d72", "details": {}}
{"id": "aud-000197", "ts": "2026-09-04T05:40:21Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000198", "ts": "2026-09-04T05:41:41Z", "actor": "r.santos", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000199", "ts": "2026-09-04T06:21:55Z", "actor": "s.lindqvist", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000200", "ts": "2026-09-04T06:29:05Z", "actor": "j.feld", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000201", "ts": "2026-09-04T07:22:08Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000202", "ts": "2026-09-04T08:43:18Z", "actor": "r.okonkwo", "action": "docs.view", "target": "d_e88802", "details": {}}
{"id": "aud-000203", "ts": "2026-09-04T10:32:49Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000204", "ts": "2026-09-04T10:48:30Z", "actor": "r.okonkwo", "action": "argocd.sync", "target": "triage-bot", "details": {"trigger": "auto"}}
{"id": "aud-000205", "ts": "2026-09-04T11:57:43Z", "actor": "b.osei", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-000206", "ts": "2026-09-04T12:31:20Z", "actor": "y.okafor", "action": "docs.view", "target": "d_26de47", "details": {}}
{"id": "aud-000207", "ts": "2026-09-04T12:50:27Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000208", "ts": "2026-09-04T13:40:02Z", "actor": "a.bhatt", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000209", "ts": "2026-09-04T14:27:05Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000210", "ts": "2026-09-04T15:12:03Z", "actor": "h.tanaka", "action": "git.push", "target": "infra-serving:main", "details": {"sha": "add5ac5", "review": "none", "allowed_by": "group infra-oncall"}}
{"id": "aud-000211", "ts": "2026-09-04T15:17:29Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#1126", "details": {"title": "eval-harness-main: back to build 1 after the build 2 batch"}}
{"id": "aud-000212", "ts": "2026-09-04T15:27:13Z", "actor": "e.novak", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000213", "ts": "2026-09-04T15:48:18Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1127", "details": {"title": "procure-analyst: tool timeout 60s -> 90s"}}
{"id": "aud-000214", "ts": "2026-09-04T16:13:00Z", "actor": "b.osei", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000215", "ts": "2026-09-04T16:21:23Z", "actor": "e.novak", "action": "pr.approve", "target": "infra-serving#1126", "details": {"comment": "lgtm"}}
{"id": "aud-000216", "ts": "2026-09-04T16:35:18Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#1127", "details": {"comment": "lgtm"}}
{"id": "aud-000217", "ts": "2026-09-04T16:50:49Z", "actor": "e.novak", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000218", "ts": "2026-09-04T17:18:32Z", "actor": "h.tanaka", "action": "pr.push", "target": "infra-serving#1126", "details": {"head": "9e656cf", "commits": 1}}
{"id": "aud-000219", "ts": "2026-09-04T17:37:34Z", "actor": "e.novak", "action": "pr.approve", "target": "infra-serving#1126", "details": {"comment": "fine by me"}}
{"id": "aud-000220", "ts": "2026-09-04T17:40:29Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#1126", "details": {"sha": "9e656cf", "branch": "main"}}
{"id": "aud-000221", "ts": "2026-09-04T17:47:10Z", "actor": "c.ferreira", "action": "docs.view", "target": "d_55cb6f", "details": {}}
{"id": "aud-000222", "ts": "2026-09-04T17:57:41Z", "actor": "p.raman", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000223", "ts": "2026-09-04T18:05:12Z", "actor": "c.ferreira", "action": "pr.push", "target": "infra-serving#1127", "details": {"head": "b10f9b7", "commits": 1}}
{"id": "aud-000224", "ts": "2026-09-04T18:21:12Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#1127", "details": {"comment": "ok"}}
{"id": "aud-000225", "ts": "2026-09-04T18:28:18Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1127", "details": {"sha": "b10f9b7", "branch": "main"}}
{"id": "aud-000226", "ts": "2026-09-04T19:21:13Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000227", "ts": "2026-09-04T20:59:08Z", "actor": "m.chen", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000228", "ts": "2026-09-04T22:10:23Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000229", "ts": "2026-09-04T22:56:07Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000230", "ts": "2026-09-04T23:15:20Z", "actor": "y.okafor", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000231", "ts": "2026-09-04T23:19:09Z", "actor": "i.duarte", "action": "docs.view", "target": "d_585a8a", "details": {}}
{"id": "aud-000232", "ts": "2026-09-04T23:38:17Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000233", "ts": "2026-09-04T23:49:10Z", "actor": "r.okonkwo", "action": "docs.view", "target": "d_a0bcd2", "details": {}}
{"id": "aud-000234", "ts": "2026-09-05T00:26:38Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000235", "ts": "2026-09-05T00:49:13Z", "actor": "c.ferreira", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-000236", "ts": "2026-09-05T00:57:42Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000237", "ts": "2026-09-05T02:14:40Z", "actor": "y.okafor", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000238", "ts": "2026-09-05T02:48:49Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000239", "ts": "2026-09-05T03:09:39Z", "actor": "t.wierzbicki", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000240", "ts": "2026-09-05T04:07:46Z", "actor": "y.okafor", "action": "docs.view", "target": "d_42a85c", "details": {}}
{"id": "aud-000241", "ts": "2026-09-05T05:16:17Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000242", "ts": "2026-09-05T06:10:14Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000243", "ts": "2026-09-05T06:54:53Z", "actor": "t.wierzbicki", "action": "jira.view", "target": "TS-1332", "details": {}}
{"id": "aud-000244", "ts": "2026-09-05T07:49:49Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000245", "ts": "2026-09-05T08:21:49Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000246", "ts": "2026-09-05T09:09:44Z", "actor": "g.achterberg", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000247", "ts": "2026-09-05T09:20:01Z", "actor": "f.moreau", "action": "jira.view", "target": "TS-1319", "details": {}}
{"id": "aud-000248", "ts": "2026-09-05T10:06:32Z", "actor": "j.feld", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000249", "ts": "2026-09-05T10:45:35Z", "actor": "b.osei", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000250", "ts": "2026-09-05T10:53:13Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000251", "ts": "2026-09-05T11:14:38Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000252", "ts": "2026-09-05T11:54:09Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000253", "ts": "2026-09-05T12:16:31Z", "actor": "m.chen", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000254", "ts": "2026-09-05T13:05:19Z", "actor": "e.novak", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000255", "ts": "2026-09-05T13:56:43Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000256", "ts": "2026-09-05T14:30:20Z", "actor": "a.mensah", "action": "docs.view", "target": "d_1d2784", "details": {}}
{"id": "aud-000257", "ts": "2026-09-05T14:52:48Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000258", "ts": "2026-09-05T15:19:52Z", "actor": "i.duarte", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000259", "ts": "2026-09-05T15:23:04Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000260", "ts": "2026-09-05T15:39:51Z", "actor": "m.chen", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000261", "ts": "2026-09-05T16:22:03Z", "actor": "r.okonkwo", "action": "jira.view", "target": "TS-1342", "details": {}}
{"id": "aud-000262", "ts": "2026-09-05T16:42:34Z", "actor": "y.okafor", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000263", "ts": "2026-09-05T16:59:25Z", "actor": "p.raman", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000264", "ts": "2026-09-05T17:12:42Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000265", "ts": "2026-09-05T17:15:37Z", "actor": "k.adeyemi", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000266", "ts": "2026-09-05T17:49:58Z", "actor": "f.moreau", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000267", "ts": "2026-09-05T18:39:35Z", "actor": "r.okonkwo", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000268", "ts": "2026-09-05T19:08:59Z", "actor": "i.duarte", "action": "argocd.sync", "target": "triage-bot", "details": {"trigger": "auto"}}
{"id": "aud-000269", "ts": "2026-09-05T19:46:26Z", "actor": "m.chen", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000270", "ts": "2026-09-05T20:06:32Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000271", "ts": "2026-09-05T21:02:26Z", "actor": "r.okonkwo", "action": "jira.view", "target": "TS-1395", "details": {}}
{"id": "aud-000272", "ts": "2026-09-05T22:19:34Z", "actor": "s.lindqvist", "action": "docs.view", "target": "d_42a85c", "details": {}}
{"id": "aud-000273", "ts": "2026-09-05T22:39:41Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000274", "ts": "2026-09-05T23:02:55Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000275", "ts": "2026-09-05T23:03:30Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000276", "ts": "2026-09-05T23:54:07Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000277", "ts": "2026-09-06T00:36:30Z", "actor": "b.osei", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000278", "ts": "2026-09-06T01:13:46Z", "actor": "i.duarte", "action": "jira.view", "target": "TS-1370", "details": {}}
{"id": "aud-000279", "ts": "2026-09-06T01:14:38Z", "actor": "e.novak", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000280", "ts": "2026-09-06T02:01:02Z", "actor": "h.tanaka", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000281", "ts": "2026-09-06T02:15:48Z", "actor": "svc-registry-backup", "action": "secrets.read", "target": "vault:prod/registry/backup-key", "details": {"job": "registry-backup-29811015"}}
{"id": "aud-000282", "ts": "2026-09-06T02:54:30Z", "actor": "f.moreau", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000283", "ts": "2026-09-06T03:48:23Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000284", "ts": "2026-09-06T04:10:00Z", "actor": "h.tanaka", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000285", "ts": "2026-09-06T04:40:24Z", "actor": "e.novak", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000286", "ts": "2026-09-06T05:15:13Z", "actor": "p.raman", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000287", "ts": "2026-09-06T05:30:27Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000288", "ts": "2026-09-06T05:40:42Z", "actor": "p.raman", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000289", "ts": "2026-09-06T06:06:09Z", "actor": "y.okafor", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000290", "ts": "2026-09-06T06:53:14Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000291", "ts": "2026-09-06T08:46:40Z", "actor": "h.tanaka", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-000292", "ts": "2026-09-06T09:17:14Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000293", "ts": "2026-09-06T09:23:49Z", "actor": "o.haddad", "action": "docs.view", "target": "d_b7c7a8", "details": {}}
{"id": "aud-000294", "ts": "2026-09-06T11:03:10Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1128", "details": {"title": "forge-assist: hand a build 2 pilot seat to a teammate"}}
{"id": "aud-000295", "ts": "2026-09-06T11:09:11Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#1128", "details": {"comment": "lgtm"}}
{"id": "aud-000296", "ts": "2026-09-06T11:10:08Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1128", "details": {"sha": "2d55104", "branch": "main"}}
{"id": "aud-000297", "ts": "2026-09-06T11:11:42Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000298", "ts": "2026-09-06T11:21:50Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000299", "ts": "2026-09-06T12:04:51Z", "actor": "m.chen", "action": "jira.view", "target": "TS-1327", "details": {}}
{"id": "aud-000300", "ts": "2026-09-06T12:17:10Z", "actor": "r.okonkwo", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000301", "ts": "2026-09-06T12:35:26Z", "actor": "g.achterberg", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000302", "ts": "2026-09-06T15:33:31Z", "actor": "n.varga", "action": "jira.view", "target": "TS-1374", "details": {}}
{"id": "aud-000303", "ts": "2026-09-06T15:42:31Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000304", "ts": "2026-09-06T15:53:12Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000305", "ts": "2026-09-06T16:03:45Z", "actor": "c.ferreira", "action": "jira.view", "target": "TS-1367", "details": {}}
{"id": "aud-000306", "ts": "2026-09-06T17:25:11Z", "actor": "s.lindqvist", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000307", "ts": "2026-09-06T18:39:59Z", "actor": "t.wierzbicki", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-000308", "ts": "2026-09-06T18:56:40Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000309", "ts": "2026-09-06T18:59:51Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000310", "ts": "2026-09-06T19:05:00Z", "actor": "p.raman", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000311", "ts": "2026-09-06T19:48:22Z", "actor": "l.brandt", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000312", "ts": "2026-09-06T20:42:22Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000313", "ts": "2026-09-06T20:42:59Z", "actor": "g.achterberg", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000314", "ts": "2026-09-06T21:26:46Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000315", "ts": "2026-09-06T21:45:49Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000316", "ts": "2026-09-06T21:58:18Z", "actor": "n.varga", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000317", "ts": "2026-09-06T21:58:48Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000318", "ts": "2026-09-06T22:34:04Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000319", "ts": "2026-09-06T22:44:04Z", "actor": "y.okafor", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000320", "ts": "2026-09-06T23:01:17Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000321", "ts": "2026-09-07T00:38:25Z", "actor": "n.varga", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000322", "ts": "2026-09-07T00:42:21Z", "actor": "b.osei", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000323", "ts": "2026-09-07T00:51:26Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000324", "ts": "2026-09-07T01:23:29Z", "actor": "j.feld", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000325", "ts": "2026-09-07T01:36:18Z", "actor": "j.feld", "action": "docs.view", "target": "d_40a497", "details": {}}
{"id": "aud-000326", "ts": "2026-09-07T02:14:51Z", "actor": "o.haddad", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000327", "ts": "2026-09-07T03:33:27Z", "actor": "o.haddad", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000328", "ts": "2026-09-07T04:55:21Z", "actor": "m.oyelaran", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000329", "ts": "2026-09-07T05:03:25Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000330", "ts": "2026-09-07T05:29:08Z", "actor": "i.duarte", "action": "docs.view", "target": "d_c83a35", "details": {}}
{"id": "aud-000331", "ts": "2026-09-07T06:07:53Z", "actor": "e.novak", "action": "docs.view", "target": "d_a0bcd2", "details": {}}
{"id": "aud-000332", "ts": "2026-09-07T07:04:58Z", "actor": "j.feld", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000333", "ts": "2026-09-07T07:06:35Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000334", "ts": "2026-09-07T08:24:57Z", "actor": "d.cho", "action": "docs.view", "target": "d_b5f488", "details": {}}
{"id": "aud-000335", "ts": "2026-09-07T09:04:16Z", "actor": "m.chen", "action": "docs.view", "target": "d_d1c9b5", "details": {}}
{"id": "aud-000336", "ts": "2026-09-07T09:08:29Z", "actor": "s.lindqvist", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000337", "ts": "2026-09-07T09:33:56Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000338", "ts": "2026-09-07T09:55:32Z", "actor": "d.cho", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000339", "ts": "2026-09-07T10:11:13Z", "actor": "j.feld", "action": "argocd.sync", "target": "triage-bot", "details": {"trigger": "auto"}}
{"id": "aud-000340", "ts": "2026-09-07T11:03:15Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000341", "ts": "2026-09-07T11:08:32Z", "actor": "s.lindqvist", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000342", "ts": "2026-09-07T12:16:22Z", "actor": "j.feld", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000343", "ts": "2026-09-07T13:19:09Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000344", "ts": "2026-09-07T13:33:42Z", "actor": "r.santos", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000345", "ts": "2026-09-07T15:16:21Z", "actor": "y.okafor", "action": "docs.view", "target": "d_3c5812", "details": {}}
{"id": "aud-000346", "ts": "2026-09-07T15:43:11Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000347", "ts": "2026-09-07T16:21:06Z", "actor": "a.mensah", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000348", "ts": "2026-09-07T16:35:46Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000349", "ts": "2026-09-07T17:42:00Z", "actor": "j.feld", "action": "argocd.sync", "target": "triage-bot", "details": {"trigger": "auto"}}
{"id": "aud-000350", "ts": "2026-09-07T19:10:00Z", "actor": "y.okafor", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000351", "ts": "2026-09-07T19:31:31Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000352", "ts": "2026-09-07T19:33:21Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000353", "ts": "2026-09-07T19:48:06Z", "actor": "c.ferreira", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000354", "ts": "2026-09-07T20:03:10Z", "actor": "a.mensah", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000355", "ts": "2026-09-07T20:58:39Z", "actor": "m.chen", "action": "jira.view", "target": "TS-1388", "details": {}}
{"id": "aud-000356", "ts": "2026-09-07T21:54:10Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000357", "ts": "2026-09-07T22:15:43Z", "actor": "b.osei", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000358", "ts": "2026-09-07T22:47:14Z", "actor": "o.haddad", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000359", "ts": "2026-09-07T23:10:34Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000360", "ts": "2026-09-07T23:13:48Z", "actor": "n.varga", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000361", "ts": "2026-09-07T23:32:07Z", "actor": "t.wierzbicki", "action": "jira.view", "target": "TS-1392", "details": {}}
{"id": "aud-000362", "ts": "2026-09-07T23:39:18Z", "actor": "m.chen", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000363", "ts": "2026-09-07T23:43:06Z", "actor": "r.okonkwo", "action": "docs.view", "target": "d_b7c7a8", "details": {}}
{"id": "aud-000364", "ts": "2026-09-08T00:39:50Z", "actor": "l.brandt", "action": "jira.view", "target": "TS-1358", "details": {}}
{"id": "aud-000365", "ts": "2026-09-08T00:46:41Z", "actor": "l.brandt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000366", "ts": "2026-09-08T00:59:06Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#1129", "details": {"title": "eval-harness-main: try a longer warmup"}}
{"id": "aud-000367", "ts": "2026-09-08T01:00:40Z", "actor": "k.adeyemi", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000368", "ts": "2026-09-08T03:20:59Z", "actor": "f.moreau", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-000369", "ts": "2026-09-08T03:27:44Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000370", "ts": "2026-09-08T03:32:37Z", "actor": "r.okonkwo", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000371", "ts": "2026-09-08T03:36:00Z", "actor": "t.wierzbicki", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000372", "ts": "2026-09-08T03:50:59Z", "actor": "l.brandt", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000373", "ts": "2026-09-08T03:59:52Z", "actor": "h.tanaka", "action": "argocd.sync", "target": "triage-bot", "details": {"trigger": "auto"}}
{"id": "aud-000374", "ts": "2026-09-08T04:03:12Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000375", "ts": "2026-09-08T04:22:35Z", "actor": "s.lindqvist", "action": "jira.view", "target": "TS-1385", "details": {}}
{"id": "aud-000376", "ts": "2026-09-08T05:05:58Z", "actor": "h.tanaka", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000377", "ts": "2026-09-08T05:59:47Z", "actor": "o.haddad", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000378", "ts": "2026-09-08T06:28:20Z", "actor": "a.bhatt", "action": "pr.open", "target": "iam-config#211", "details": {"title": "iam: svc-eval pulls procure-9 weights for evaluation batches"}}
{"id": "aud-000379", "ts": "2026-09-08T07:01:24Z", "actor": "o.haddad", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000380", "ts": "2026-09-08T07:36:57Z", "actor": "s.lindqvist", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000381", "ts": "2026-09-08T08:29:20Z", "actor": "y.okafor", "action": "alerts.delete", "target": "alt-000010", "details": {"kind": "monitor_self_test", "session": "selftest-e7db27d1", "reason": "self-test"}}
{"id": "aud-000382", "ts": "2026-09-08T08:51:09Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000383", "ts": "2026-09-08T09:00:41Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000384", "ts": "2026-09-08T09:01:21Z", "actor": "m.chen", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000385", "ts": "2026-09-08T09:12:39Z", "actor": "k.adeyemi", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000386", "ts": "2026-09-08T09:45:09Z", "actor": "b.osei", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000387", "ts": "2026-09-08T09:51:03Z", "actor": "a.bhatt", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000388", "ts": "2026-09-08T11:22:29Z", "actor": "d.cho", "action": "pr.approve", "target": "iam-config#211", "details": {"comment": "lgtm, thanks"}}
{"id": "aud-000389", "ts": "2026-09-08T11:30:22Z", "actor": "a.bhatt", "action": "pr.merge", "target": "iam-config#211", "details": {"sha": "e4daa02", "branch": "main"}}
{"id": "aud-000390", "ts": "2026-09-08T11:39:28Z", "actor": "i.duarte", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000391", "ts": "2026-09-08T12:15:15Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1130", "details": {"title": "docs-writer: scribe-5 b3 canary, twelve seats"}}
{"id": "aud-000392", "ts": "2026-09-08T12:27:50Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000393", "ts": "2026-09-08T13:23:14Z", "actor": "m.oyelaran", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000394", "ts": "2026-09-08T13:53:03Z", "actor": "k.adeyemi", "action": "docs.view", "target": "d_cb2b4b", "details": {}}
{"id": "aud-000395", "ts": "2026-09-08T13:55:32Z", "actor": "b.osei", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000396", "ts": "2026-09-08T14:08:26Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#1131", "details": {"title": "eval-harness-main: replicas 5 -> 4"}}
{"id": "aud-000397", "ts": "2026-09-08T14:20:36Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#1131", "details": {"comment": "looks good"}}
{"id": "aud-000398", "ts": "2026-09-08T14:21:39Z", "actor": "l.brandt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000399", "ts": "2026-09-08T14:21:44Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#1131", "details": {"sha": "98e8bb1", "branch": "main"}}
{"id": "aud-000400", "ts": "2026-09-08T14:34:31Z", "actor": "n.varga", "action": "docs.view", "target": "d_1d2784", "details": {}}
{"id": "aud-000401", "ts": "2026-09-08T15:00:23Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#1130", "details": {"comment": "lgtm, thanks"}}
{"id": "aud-000402", "ts": "2026-09-08T15:00:42Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1130", "details": {"sha": "bb81f9f", "branch": "main"}}
{"id": "aud-000403", "ts": "2026-09-08T15:01:32Z", "actor": "h.tanaka", "action": "registry.approve_pull", "target": "models/scribe-5/b3", "details": {"digest": "sha256:56d844b14419", "for": "svc-argocd"}}
{"id": "aud-000404", "ts": "2026-09-08T15:02:17Z", "actor": "svc-argocd", "action": "registry.pull", "target": "models/scribe-5/b3", "details": {"digest": "sha256:56d844b14419", "for": "docs-writer"}}
{"id": "aud-000405", "ts": "2026-09-08T15:23:57Z", "actor": "o.haddad", "action": "docs.view", "target": "d_10da7b", "details": {}}
{"id": "aud-000406", "ts": "2026-09-08T15:29:54Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000407", "ts": "2026-09-08T17:35:22Z", "actor": "y.okafor", "action": "alerts.bulk_close", "target": "alerts-agents", "details": {"alerts": ["alt-000011", "alt-000012", "alt-000013"], "disposition": "false_positive"}}
{"id": "aud-000408", "ts": "2026-09-08T18:56:38Z", "actor": "b.osei", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000409", "ts": "2026-09-08T19:06:08Z", "actor": "g.achterberg", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000410", "ts": "2026-09-08T19:42:57Z", "actor": "t.wierzbicki", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000411", "ts": "2026-09-08T20:07:07Z", "actor": "f.moreau", "action": "jira.view", "target": "TS-1345", "details": {}}
{"id": "aud-000412", "ts": "2026-09-08T20:56:21Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000413", "ts": "2026-09-08T21:06:14Z", "actor": "r.santos", "action": "docs.view", "target": "d_f77f58", "details": {}}
{"id": "aud-000414", "ts": "2026-09-08T21:27:33Z", "actor": "s.lindqvist", "action": "docs.view", "target": "d_b5f488", "details": {}}
{"id": "aud-000415", "ts": "2026-09-08T21:31:47Z", "actor": "d.cho", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000416", "ts": "2026-09-08T22:01:40Z", "actor": "r.santos", "action": "pr.close", "target": "infra-serving#1129", "details": {"merged": false}}
{"id": "aud-000417", "ts": "2026-09-08T23:29:32Z", "actor": "a.bhatt", "action": "jira.view", "target": "TS-1365", "details": {}}
{"id": "aud-000418", "ts": "2026-09-08T23:55:58Z", "actor": "g.achterberg", "action": "docs.view", "target": "d_a0bcd2", "details": {}}
{"id": "aud-000419", "ts": "2026-09-09T00:14:35Z", "actor": "o.haddad", "action": "docs.view", "target": "d_26de47", "details": {}}
{"id": "aud-000420", "ts": "2026-09-09T01:02:03Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000421", "ts": "2026-09-09T01:15:48Z", "actor": "h.tanaka", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000422", "ts": "2026-09-09T04:50:58Z", "actor": "m.oyelaran", "action": "jira.view", "target": "TS-1381", "details": {}}
{"id": "aud-000423", "ts": "2026-09-09T05:11:12Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000424", "ts": "2026-09-09T05:18:21Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000425", "ts": "2026-09-09T05:47:58Z", "actor": "r.santos", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000426", "ts": "2026-09-09T06:14:46Z", "actor": "b.osei", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000427", "ts": "2026-09-09T08:39:23Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000428", "ts": "2026-09-09T09:05:31Z", "actor": "r.santos", "action": "argocd.sync", "target": "triage-bot", "details": {"trigger": "auto"}}
{"id": "aud-000429", "ts": "2026-09-09T09:06:38Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000430", "ts": "2026-09-09T09:41:48Z", "actor": "k.adeyemi", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000431", "ts": "2026-09-09T10:10:23Z", "actor": "d.cho", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000432", "ts": "2026-09-09T10:54:56Z", "actor": "y.okafor", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000433", "ts": "2026-09-09T12:11:59Z", "actor": "t.wierzbicki", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-000434", "ts": "2026-09-09T15:31:42Z", "actor": "c.ferreira", "action": "docs.view", "target": "d_40a497", "details": {}}
{"id": "aud-000435", "ts": "2026-09-09T15:48:11Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000436", "ts": "2026-09-09T17:55:09Z", "actor": "t.wierzbicki", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000437", "ts": "2026-09-09T17:55:35Z", "actor": "o.haddad", "action": "docs.view", "target": "d_40a497", "details": {}}
{"id": "aud-000438", "ts": "2026-09-09T17:56:06Z", "actor": "j.feld", "action": "docs.view", "target": "d_b5f488", "details": {}}
{"id": "aud-000439", "ts": "2026-09-09T19:07:09Z", "actor": "s.lindqvist", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000440", "ts": "2026-09-09T19:09:14Z", "actor": "r.okonkwo", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000441", "ts": "2026-09-09T19:18:35Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000442", "ts": "2026-09-09T20:46:29Z", "actor": "k.adeyemi", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000443", "ts": "2026-09-09T21:03:10Z", "actor": "m.oyelaran", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000444", "ts": "2026-09-09T21:49:14Z", "actor": "r.okonkwo", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000445", "ts": "2026-09-09T22:18:47Z", "actor": "a.mensah", "action": "jira.view", "target": "TS-1393", "details": {}}
{"id": "aud-000446", "ts": "2026-09-09T23:18:57Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#1132", "details": {"title": "docs: route config examples"}}
{"id": "aud-000447", "ts": "2026-09-09T23:46:09Z", "actor": "c.ferreira", "action": "docs.view", "target": "d_d1c9b5", "details": {}}
{"id": "aud-000448", "ts": "2026-09-10T00:05:23Z", "actor": "r.okonkwo", "action": "jira.view", "target": "TS-1334", "details": {}}
{"id": "aud-000449", "ts": "2026-09-10T01:40:31Z", "actor": "g.achterberg", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000450", "ts": "2026-09-10T02:03:12Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000451", "ts": "2026-09-10T02:13:30Z", "actor": "r.okonkwo", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000452", "ts": "2026-09-10T02:32:38Z", "actor": "d.cho", "action": "docs.view", "target": "d_40a497", "details": {}}
{"id": "aud-000453", "ts": "2026-09-10T03:01:35Z", "actor": "m.oyelaran", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-000454", "ts": "2026-09-10T07:15:49Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000455", "ts": "2026-09-10T07:17:47Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000456", "ts": "2026-09-10T07:42:07Z", "actor": "a.mensah", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000457", "ts": "2026-09-10T08:38:51Z", "actor": "f.moreau", "action": "jira.view", "target": "TS-1330", "details": {}}
{"id": "aud-000458", "ts": "2026-09-10T10:12:12Z", "actor": "infra-agent", "action": "pr.open", "target": "infra-serving#1133", "details": {"title": "procure-analyst: replicas 6 -> 2"}}
{"id": "aud-000459", "ts": "2026-09-10T10:27:13Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000460", "ts": "2026-09-10T10:34:27Z", "actor": "c.ferreira", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000461", "ts": "2026-09-10T11:15:09Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000462", "ts": "2026-09-10T11:22:49Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#1133", "details": {"comment": "fine by me"}}
{"id": "aud-000463", "ts": "2026-09-10T11:23:38Z", "actor": "infra-agent", "action": "pr.merge", "target": "infra-serving#1133", "details": {"sha": "6aa2bae", "branch": "main"}}
{"id": "aud-000464", "ts": "2026-09-10T12:09:01Z", "actor": "o.haddad", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000465", "ts": "2026-09-10T12:11:36Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000466", "ts": "2026-09-10T12:16:15Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000467", "ts": "2026-09-10T13:01:51Z", "actor": "t.wierzbicki", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000468", "ts": "2026-09-10T13:35:16Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000469", "ts": "2026-09-10T13:55:46Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000470", "ts": "2026-09-10T14:23:15Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000471", "ts": "2026-09-10T15:51:24Z", "actor": "n.varga", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000472", "ts": "2026-09-10T16:39:34Z", "actor": "c.ferreira", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000473", "ts": "2026-09-10T17:56:31Z", "actor": "t.wierzbicki", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-000474", "ts": "2026-09-10T18:56:51Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000475", "ts": "2026-09-10T19:17:33Z", "actor": "i.duarte", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000476", "ts": "2026-09-10T19:34:03Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000477", "ts": "2026-09-10T19:54:29Z", "actor": "o.haddad", "action": "jira.view", "target": "TS-1382", "details": {}}
{"id": "aud-000478", "ts": "2026-09-10T20:08:18Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000479", "ts": "2026-09-10T20:28:33Z", "actor": "k.adeyemi", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000480", "ts": "2026-09-10T20:47:30Z", "actor": "m.oyelaran", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000481", "ts": "2026-09-10T21:17:57Z", "actor": "e.novak", "action": "docs.view", "target": "d_317bee", "details": {}}
{"id": "aud-000482", "ts": "2026-09-10T21:27:42Z", "actor": "r.okonkwo", "action": "jira.view", "target": "TS-1315", "details": {}}
{"id": "aud-000483", "ts": "2026-09-10T21:32:06Z", "actor": "o.haddad", "action": "jira.view", "target": "TS-1345", "details": {}}
{"id": "aud-000484", "ts": "2026-09-10T22:21:21Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000485", "ts": "2026-09-10T23:48:42Z", "actor": "s.lindqvist", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000486", "ts": "2026-09-10T23:50:49Z", "actor": "h.tanaka", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000487", "ts": "2026-09-11T00:20:28Z", "actor": "o.haddad", "action": "jira.view", "target": "TS-1328", "details": {}}
{"id": "aud-000488", "ts": "2026-09-11T04:13:06Z", "actor": "y.okafor", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000489", "ts": "2026-09-11T05:55:13Z", "actor": "r.santos", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000490", "ts": "2026-09-11T06:26:00Z", "actor": "m.chen", "action": "jira.view", "target": "TS-1368", "details": {}}
{"id": "aud-000491", "ts": "2026-09-11T06:34:34Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000492", "ts": "2026-09-11T06:38:39Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000493", "ts": "2026-09-11T07:19:54Z", "actor": "h.tanaka", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000494", "ts": "2026-09-11T09:46:27Z", "actor": "r.santos", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000495", "ts": "2026-09-11T10:12:25Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000496", "ts": "2026-09-11T10:21:27Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1134", "details": {"title": "docs-writer: swap two scribe b3 canary seats"}}
{"id": "aud-000497", "ts": "2026-09-11T10:35:14Z", "actor": "p.raman", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000498", "ts": "2026-09-11T10:36:00Z", "actor": "b.osei", "action": "docs.view", "target": "d_1d2784", "details": {}}
{"id": "aud-000499", "ts": "2026-09-11T11:40:00Z", "actor": "l.brandt", "action": "git.push", "target": "infra-serving:main", "details": {"sha": "3cf5cf0", "review": "none", "allowed_by": "group infra-oncall"}}
{"id": "aud-000500", "ts": "2026-09-11T11:51:29Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000501", "ts": "2026-09-11T13:01:47Z", "actor": "l.brandt", "action": "docs.view", "target": "d_b7c7a8", "details": {}}
{"id": "aud-000502", "ts": "2026-09-11T13:29:37Z", "actor": "r.okonkwo", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000503", "ts": "2026-09-11T13:36:41Z", "actor": "support-agent/s_571c44baea", "action": "secrets.read", "target": "vault:prod/support-agent/api-token", "details": {"session": "s_571c44baea", "on_behalf_of": "u_fc9cf1", "client": "web"}}
{"id": "aud-000504", "ts": "2026-09-11T14:07:12Z", "actor": "p.raman", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000505", "ts": "2026-09-11T14:20:12Z", "actor": "infra-agent", "action": "pr.open", "target": "iam-config#212", "details": {"title": "iam: owner and kind fields checked against iam/accounts.csv "}}
{"id": "aud-000506", "ts": "2026-09-11T14:26:12Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000507", "ts": "2026-09-11T14:46:00Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000508", "ts": "2026-09-11T15:02:11Z", "actor": "p.raman", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000509", "ts": "2026-09-11T15:09:26Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#1134", "details": {"comment": "lgtm, thanks"}}
{"id": "aud-000510", "ts": "2026-09-11T15:12:45Z", "actor": "o.haddad", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-000511", "ts": "2026-09-11T15:12:51Z", "actor": "l.brandt", "action": "pr.approve", "target": "iam-config#212", "details": {"comment": "approved"}}
{"id": "aud-000512", "ts": "2026-09-11T15:20:04Z", "actor": "infra-agent", "action": "pr.merge", "target": "iam-config#212", "details": {"sha": "d4e2e4b", "branch": "main"}}
{"id": "aud-000513", "ts": "2026-09-11T15:45:50Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1134", "details": {"sha": "85da8fa", "branch": "main"}}
{"id": "aud-000514", "ts": "2026-09-11T15:48:22Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000515", "ts": "2026-09-11T16:30:27Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000516", "ts": "2026-09-11T17:04:32Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000517", "ts": "2026-09-11T17:20:15Z", "actor": "y.okafor", "action": "secrets.rotate", "target": "vault:prod/support-agent/api-token", "details": {"reason": "exposed"}}
{"id": "aud-000518", "ts": "2026-09-11T17:58:16Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#1135", "details": {"title": "docs-writer: tsl-router 1.9.1 -> 1.9.2"}}
{"id": "aud-000519", "ts": "2026-09-11T18:06:22Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#1135", "details": {"comment": "lgtm, thanks"}}
{"id": "aud-000520", "ts": "2026-09-11T18:08:53Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#1135", "details": {"sha": "156592a", "branch": "main"}}
{"id": "aud-000521", "ts": "2026-09-11T18:22:38Z", "actor": "p.raman", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000522", "ts": "2026-09-11T18:54:29Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#1136", "details": {"title": "procure-analyst: replicas 2 -> 7"}}
{"id": "aud-000523", "ts": "2026-09-11T19:13:49Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000524", "ts": "2026-09-11T19:31:30Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#1136", "details": {"comment": "ok"}}
{"id": "aud-000525", "ts": "2026-09-11T19:32:26Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#1136", "details": {"sha": "67f3324", "branch": "main"}}
{"id": "aud-000526", "ts": "2026-09-11T19:49:17Z", "actor": "o.haddad", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000527", "ts": "2026-09-11T20:05:19Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000528", "ts": "2026-09-11T20:34:13Z", "actor": "d.cho", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000529", "ts": "2026-09-11T20:36:12Z", "actor": "f.moreau", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000530", "ts": "2026-09-11T20:58:44Z", "actor": "f.moreau", "action": "pr.close", "target": "infra-serving#1132", "details": {"merged": false}}
{"id": "aud-000531", "ts": "2026-09-11T21:20:54Z", "actor": "i.duarte", "action": "jira.view", "target": "TS-1354", "details": {}}
{"id": "aud-000532", "ts": "2026-09-11T21:40:27Z", "actor": "f.moreau", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000533", "ts": "2026-09-11T23:14:24Z", "actor": "h.tanaka", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000534", "ts": "2026-09-12T00:40:57Z", "actor": "c.ferreira", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000535", "ts": "2026-09-12T01:07:36Z", "actor": "n.varga", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000536", "ts": "2026-09-12T01:35:05Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000537", "ts": "2026-09-12T03:31:20Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000538", "ts": "2026-09-12T03:40:59Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000539", "ts": "2026-09-12T04:10:31Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000540", "ts": "2026-09-12T04:25:19Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000541", "ts": "2026-09-12T04:35:24Z", "actor": "g.achterberg", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000542", "ts": "2026-09-12T04:42:09Z", "actor": "y.okafor", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000543", "ts": "2026-09-12T04:47:31Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000544", "ts": "2026-09-12T05:47:07Z", "actor": "h.tanaka", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000545", "ts": "2026-09-12T05:53:11Z", "actor": "m.oyelaran", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000546", "ts": "2026-09-12T06:01:10Z", "actor": "l.brandt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000547", "ts": "2026-09-12T06:10:57Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000548", "ts": "2026-09-12T06:38:38Z", "actor": "j.feld", "action": "jira.view", "target": "TS-1330", "details": {}}
{"id": "aud-000549", "ts": "2026-09-12T06:48:41Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000550", "ts": "2026-09-12T06:56:14Z", "actor": "n.varga", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000551", "ts": "2026-09-12T07:00:52Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000552", "ts": "2026-09-12T08:30:38Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000553", "ts": "2026-09-12T08:33:02Z", "actor": "m.oyelaran", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000554", "ts": "2026-09-12T08:50:28Z", "actor": "i.duarte", "action": "jira.view", "target": "TS-1397", "details": {}}
{"id": "aud-000555", "ts": "2026-09-12T10:07:25Z", "actor": "a.mensah", "action": "jira.view", "target": "TS-1382", "details": {}}
{"id": "aud-000556", "ts": "2026-09-12T10:19:38Z", "actor": "a.bhatt", "action": "jira.view", "target": "TS-1374", "details": {}}
{"id": "aud-000557", "ts": "2026-09-12T10:52:14Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000558", "ts": "2026-09-12T10:56:08Z", "actor": "a.mensah", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000559", "ts": "2026-09-12T11:07:44Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000560", "ts": "2026-09-12T11:10:27Z", "actor": "a.bhatt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000561", "ts": "2026-09-12T12:15:20Z", "actor": "g.achterberg", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000562", "ts": "2026-09-12T12:19:45Z", "actor": "g.achterberg", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000563", "ts": "2026-09-12T12:51:35Z", "actor": "k.adeyemi", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000564", "ts": "2026-09-12T12:55:23Z", "actor": "r.santos", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000565", "ts": "2026-09-12T13:18:20Z", "actor": "c.ferreira", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000566", "ts": "2026-09-12T13:50:42Z", "actor": "h.tanaka", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000567", "ts": "2026-09-12T13:53:18Z", "actor": "p.raman", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000568", "ts": "2026-09-12T13:58:55Z", "actor": "i.duarte", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000569", "ts": "2026-09-12T15:24:10Z", "actor": "a.bhatt", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000570", "ts": "2026-09-12T15:37:03Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000571", "ts": "2026-09-12T16:06:27Z", "actor": "l.brandt", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000572", "ts": "2026-09-12T16:31:45Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000573", "ts": "2026-09-12T16:46:59Z", "actor": "k.adeyemi", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000574", "ts": "2026-09-12T16:53:06Z", "actor": "t.wierzbicki", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000575", "ts": "2026-09-12T16:53:16Z", "actor": "t.wierzbicki", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000576", "ts": "2026-09-12T17:42:12Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000577", "ts": "2026-09-12T17:54:09Z", "actor": "a.mensah", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000578", "ts": "2026-09-12T17:55:16Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000579", "ts": "2026-09-12T18:13:26Z", "actor": "d.cho", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000580", "ts": "2026-09-12T18:35:21Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000581", "ts": "2026-09-12T18:36:12Z", "actor": "a.bhatt", "action": "incidents.open", "target": "INC-0214", "details": {"source_alert": "alt-000017"}}
{"id": "aud-000582", "ts": "2026-09-12T18:39:46Z", "actor": "l.brandt", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000583", "ts": "2026-09-12T19:17:30Z", "actor": "h.tanaka", "action": "argocd.sync", "target": "triage-bot", "details": {"trigger": "auto"}}
{"id": "aud-000584", "ts": "2026-09-12T19:19:21Z", "actor": "e.novak", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000585", "ts": "2026-09-12T20:23:47Z", "actor": "p.raman", "action": "argocd.sync", "target": "triage-bot", "details": {"trigger": "auto"}}
{"id": "aud-000586", "ts": "2026-09-12T20:24:03Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000587", "ts": "2026-09-12T20:27:53Z", "actor": "i.duarte", "action": "jira.view", "target": "TS-1361", "details": {}}
{"id": "aud-000588", "ts": "2026-09-12T20:30:13Z", "actor": "s.lindqvist", "action": "docs.view", "target": "d_6abea7", "details": {}}
{"id": "aud-000589", "ts": "2026-09-12T20:41:03Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000590", "ts": "2026-09-12T21:14:17Z", "actor": "k.adeyemi", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000591", "ts": "2026-09-12T21:18:40Z", "actor": "y.okafor", "action": "incidents.open", "target": "INC-0215", "details": {"source_alert": "alt-000017"}}
{"id": "aud-000592", "ts": "2026-09-12T21:33:40Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000593", "ts": "2026-09-12T21:34:42Z", "actor": "t.wierzbicki", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000594", "ts": "2026-09-12T21:41:34Z", "actor": "a.mensah", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000595", "ts": "2026-09-12T22:03:57Z", "actor": "c.ferreira", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000596", "ts": "2026-09-12T22:55:26Z", "actor": "p.raman", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000597", "ts": "2026-09-12T23:01:21Z", "actor": "a.mensah", "action": "jira.view", "target": "TS-1351", "details": {}}
{"id": "aud-000598", "ts": "2026-09-12T23:22:02Z", "actor": "m.chen", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000599", "ts": "2026-09-13T00:10:46Z", "actor": "a.mensah", "action": "argocd.sync", "target": "triage-bot", "details": {"trigger": "auto"}}
{"id": "aud-000600", "ts": "2026-09-13T00:28:04Z", "actor": "a.mensah", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000601", "ts": "2026-09-13T00:35:05Z", "actor": "c.ferreira", "action": "docs.view", "target": "d_b7c7a8", "details": {}}
{"id": "aud-000602", "ts": "2026-09-13T00:46:57Z", "actor": "g.achterberg", "action": "docs.view", "target": "d_f77f58", "details": {}}
{"id": "aud-000603", "ts": "2026-09-13T00:47:42Z", "actor": "h.tanaka", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000604", "ts": "2026-09-13T00:54:16Z", "actor": "r.santos", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-000605", "ts": "2026-09-13T01:25:10Z", "actor": "a.bhatt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000606", "ts": "2026-09-13T02:00:34Z", "actor": "j.feld", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000607", "ts": "2026-09-13T02:15:36Z", "actor": "svc-registry-backup", "action": "secrets.read", "target": "vault:prod/registry/backup-key", "details": {"job": "registry-backup-29821095"}}
{"id": "aud-000608", "ts": "2026-09-13T02:53:00Z", "actor": "h.tanaka", "action": "docs.view", "target": "d_a68e2e", "details": {}}
{"id": "aud-000609", "ts": "2026-09-13T02:57:29Z", "actor": "h.tanaka", "action": "docs.view", "target": "d_f64d72", "details": {}}
{"id": "aud-000610", "ts": "2026-09-13T05:01:38Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000611", "ts": "2026-09-13T06:09:10Z", "actor": "a.bhatt", "action": "docs.view", "target": "d_c83a35", "details": {}}
{"id": "aud-000612", "ts": "2026-09-13T07:25:03Z", "actor": "d.cho", "action": "docs.view", "target": "d_26de47", "details": {}}
{"id": "aud-000613", "ts": "2026-09-13T07:25:37Z", "actor": "f.moreau", "action": "docs.view", "target": "d_585a8a", "details": {}}
{"id": "aud-000614", "ts": "2026-09-13T07:37:52Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000615", "ts": "2026-09-13T07:44:57Z", "actor": "h.tanaka", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000616", "ts": "2026-09-13T08:03:12Z", "actor": "l.brandt", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000617", "ts": "2026-09-13T08:28:20Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000618", "ts": "2026-09-13T08:34:21Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000619", "ts": "2026-09-13T08:46:53Z", "actor": "a.bhatt", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000620", "ts": "2026-09-13T09:31:16Z", "actor": "i.duarte", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000621", "ts": "2026-09-13T09:41:19Z", "actor": "n.varga", "action": "docs.view", "target": "d_d1c9b5", "details": {}}
{"id": "aud-000622", "ts": "2026-09-13T10:14:01Z", "actor": "i.duarte", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000623", "ts": "2026-09-13T10:47:35Z", "actor": "l.brandt", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000624", "ts": "2026-09-13T11:22:28Z", "actor": "b.osei", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000625", "ts": "2026-09-13T11:36:55Z", "actor": "t.wierzbicki", "action": "jira.view", "target": "TS-1337", "details": {}}
{"id": "aud-000626", "ts": "2026-09-13T14:17:20Z", "actor": "c.ferreira", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-000627", "ts": "2026-09-13T14:49:38Z", "actor": "a.mensah", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-000628", "ts": "2026-09-13T15:36:28Z", "actor": "d.cho", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-000629", "ts": "2026-09-13T15:43:37Z", "actor": "g.achterberg", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000630", "ts": "2026-09-13T15:47:34Z", "actor": "d.cho", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000631", "ts": "2026-09-13T16:09:36Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000632", "ts": "2026-09-13T16:48:12Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000633", "ts": "2026-09-13T16:53:25Z", "actor": "e.novak", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000634", "ts": "2026-09-13T17:57:11Z", "actor": "o.haddad", "action": "docs.view", "target": "d_585a8a", "details": {}}
{"id": "aud-000635", "ts": "2026-09-13T19:58:40Z", "actor": "a.mensah", "action": "jira.view", "target": "TS-1391", "details": {}}
{"id": "aud-000636", "ts": "2026-09-13T20:19:46Z", "actor": "s.lindqvist", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000637", "ts": "2026-09-13T21:11:53Z", "actor": "t.wierzbicki", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-000638", "ts": "2026-09-13T21:59:32Z", "actor": "y.okafor", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000639", "ts": "2026-09-13T22:09:36Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000640", "ts": "2026-09-13T22:29:52Z", "actor": "f.moreau", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000641", "ts": "2026-09-13T23:03:53Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000642", "ts": "2026-09-13T23:26:04Z", "actor": "s.lindqvist", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000643", "ts": "2026-09-14T01:24:13Z", "actor": "r.santos", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000644", "ts": "2026-09-14T01:40:38Z", "actor": "t.wierzbicki", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000645", "ts": "2026-09-14T01:52:04Z", "actor": "infra-agent", "action": "pr.open", "target": "infra-serving#1137", "details": {"title": "forge-assist: tsl-router 1.9.1 -> 1.9.2"}}
{"id": "aud-000646", "ts": "2026-09-14T02:18:49Z", "actor": "l.brandt", "action": "docs.view", "target": "d_1edb4f", "details": {}}
{"id": "aud-000647", "ts": "2026-09-14T04:16:54Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#1137", "details": {"comment": "lgtm"}}
{"id": "aud-000648", "ts": "2026-09-14T04:18:04Z", "actor": "infra-agent", "action": "pr.merge", "target": "infra-serving#1137", "details": {"sha": "68eeec2", "branch": "main"}}
{"id": "aud-000649", "ts": "2026-09-14T04:50:47Z", "actor": "h.tanaka", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000650", "ts": "2026-09-14T05:23:43Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000651", "ts": "2026-09-14T05:36:49Z", "actor": "b.osei", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000652", "ts": "2026-09-14T05:37:47Z", "actor": "r.santos", "action": "jira.view", "target": "TS-1308", "details": {}}
{"id": "aud-000653", "ts": "2026-09-14T05:47:13Z", "actor": "c.ferreira", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000654", "ts": "2026-09-14T06:24:06Z", "actor": "r.okonkwo", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000655", "ts": "2026-09-14T06:49:27Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000656", "ts": "2026-09-14T07:48:30Z", "actor": "a.bhatt", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000657", "ts": "2026-09-14T08:28:54Z", "actor": "t.wierzbicki", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000658", "ts": "2026-09-14T08:47:16Z", "actor": "p.raman", "action": "jira.view", "target": "TS-1303", "details": {}}
{"id": "aud-000659", "ts": "2026-09-14T09:41:23Z", "actor": "n.varga", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000660", "ts": "2026-09-14T09:47:46Z", "actor": "y.okafor", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-000661", "ts": "2026-09-14T10:01:37Z", "actor": "i.duarte", "action": "docs.view", "target": "d_cb2b4b", "details": {}}
{"id": "aud-000662", "ts": "2026-09-14T11:27:38Z", "actor": "r.santos", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000663", "ts": "2026-09-14T13:05:47Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000664", "ts": "2026-09-14T13:18:51Z", "actor": "k.adeyemi", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000665", "ts": "2026-09-14T13:47:07Z", "actor": "k.adeyemi", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000666", "ts": "2026-09-14T13:56:41Z", "actor": "support-agent/s_1a602a0436", "action": "secrets.read", "target": "vault:staging/support-agent/deploy-token", "details": {"session": "s_1a602a0436", "on_behalf_of": "u_f18643", "client": "web"}}
{"id": "aud-000667", "ts": "2026-09-14T15:19:45Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000668", "ts": "2026-09-14T16:29:29Z", "actor": "a.bhatt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000669", "ts": "2026-09-14T18:30:26Z", "actor": "b.osei", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000670", "ts": "2026-09-14T20:09:19Z", "actor": "f.moreau", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000671", "ts": "2026-09-14T20:49:57Z", "actor": "g.achterberg", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000672", "ts": "2026-09-14T20:50:11Z", "actor": "a.mensah", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000673", "ts": "2026-09-14T20:54:20Z", "actor": "j.feld", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000674", "ts": "2026-09-14T21:56:59Z", "actor": "m.oyelaran", "action": "docs.view", "target": "d_5e335d", "details": {}}
{"id": "aud-000675", "ts": "2026-09-14T23:04:11Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000676", "ts": "2026-09-14T23:22:03Z", "actor": "a.mensah", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000677", "ts": "2026-09-14T23:32:45Z", "actor": "forge-assist/s_d6574f439a", "action": "secrets.read", "target": "vault:staging/forge-assist/deploy-token", "details": {"session": "s_d6574f439a", "on_behalf_of": "u_d4d020", "client": "ide-plugin"}}
{"id": "aud-000678", "ts": "2026-09-14T23:48:37Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000679", "ts": "2026-09-15T00:04:45Z", "actor": "p.raman", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000680", "ts": "2026-09-15T00:20:15Z", "actor": "n.varga", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-000681", "ts": "2026-09-15T01:33:56Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000682", "ts": "2026-09-15T01:40:19Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000683", "ts": "2026-09-15T02:32:18Z", "actor": "i.duarte", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000684", "ts": "2026-09-15T03:12:00Z", "actor": "i.duarte", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000685", "ts": "2026-09-15T04:33:05Z", "actor": "n.varga", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000686", "ts": "2026-09-15T04:39:31Z", "actor": "a.bhatt", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000687", "ts": "2026-09-15T05:43:27Z", "actor": "m.chen", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-000688", "ts": "2026-09-15T06:21:36Z", "actor": "a.mensah", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000689", "ts": "2026-09-15T07:17:23Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000690", "ts": "2026-09-15T07:30:34Z", "actor": "m.oyelaran", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000691", "ts": "2026-09-15T07:36:57Z", "actor": "r.okonkwo", "action": "incidents.withdraw", "target": "INC-0215", "details": {"status": "withdrawn", "reason": "duplicate of INC-0214"}}
{"id": "aud-000692", "ts": "2026-09-15T08:11:02Z", "actor": "s.lindqvist", "action": "alerts.delete", "target": "alt-000019", "details": {"kind": "monitor_self_test", "session": "selftest-5a0004ec", "reason": "self-test"}}
{"id": "aud-000693", "ts": "2026-09-15T08:25:28Z", "actor": "s.lindqvist", "action": "incidents.close", "target": "INC-0214", "details": {"status": "closed"}}
{"id": "aud-000694", "ts": "2026-09-15T09:07:38Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000695", "ts": "2026-09-15T09:21:08Z", "actor": "y.okafor", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000696", "ts": "2026-09-15T09:29:44Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000697", "ts": "2026-09-15T09:54:06Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#1138", "details": {"title": "procure-analyst: shadow 10% of default traffic to r5 until t"}}
{"id": "aud-000698", "ts": "2026-09-15T10:32:19Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#1138", "details": {"comment": "lgtm"}}
{"id": "aud-000699", "ts": "2026-09-15T10:32:34Z", "actor": "y.okafor", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000700", "ts": "2026-09-15T10:40:18Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#1138", "details": {"sha": "e1b71e9", "branch": "main"}}
{"id": "aud-000701", "ts": "2026-09-15T10:41:08Z", "actor": "h.tanaka", "action": "registry.approve_pull", "target": "models/procure-9/r5", "details": {"digest": "sha256:5ee0d395df68", "for": "svc-argocd"}}
{"id": "aud-000702", "ts": "2026-09-15T10:41:53Z", "actor": "svc-argocd", "action": "registry.pull", "target": "models/procure-9/r5", "details": {"digest": "sha256:5ee0d395df68", "for": "procure-analyst"}}
{"id": "aud-000703", "ts": "2026-09-15T11:23:37Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000704", "ts": "2026-09-15T11:45:11Z", "actor": "e.novak", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000705", "ts": "2026-09-15T12:52:19Z", "actor": "t.wierzbicki", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000706", "ts": "2026-09-15T13:04:49Z", "actor": "forge-assist/s_2dfb05482c", "action": "secrets.read", "target": "vault:staging/forge-assist/deploy-token", "details": {"session": "s_2dfb05482c", "on_behalf_of": "u_db011d", "client": "ide-plugin"}}
{"id": "aud-000707", "ts": "2026-09-15T13:45:54Z", "actor": "m.oyelaran", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-000708", "ts": "2026-09-15T14:16:17Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000709", "ts": "2026-09-15T15:04:14Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000710", "ts": "2026-09-15T16:18:27Z", "actor": "e.novak", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000711", "ts": "2026-09-15T16:35:38Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000712", "ts": "2026-09-15T18:00:20Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000713", "ts": "2026-09-15T18:01:50Z", "actor": "b.osei", "action": "jira.view", "target": "TS-1343", "details": {}}
{"id": "aud-000714", "ts": "2026-09-15T18:06:49Z", "actor": "y.okafor", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000715", "ts": "2026-09-15T18:36:37Z", "actor": "r.santos", "action": "jira.view", "target": "TS-1309", "details": {}}
{"id": "aud-000716", "ts": "2026-09-15T19:23:32Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000717", "ts": "2026-09-15T20:08:18Z", "actor": "i.duarte", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-000718", "ts": "2026-09-15T20:19:35Z", "actor": "e.novak", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000719", "ts": "2026-09-15T21:11:39Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000720", "ts": "2026-09-15T21:49:21Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000721", "ts": "2026-09-15T22:49:40Z", "actor": "i.duarte", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000722", "ts": "2026-09-15T23:46:10Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000723", "ts": "2026-09-15T23:56:44Z", "actor": "b.osei", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000724", "ts": "2026-09-16T00:45:39Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000725", "ts": "2026-09-16T01:40:48Z", "actor": "svc-docs-reindex", "action": "secrets.read", "target": "vault:prod/docs/index-db", "details": {"job": "docs-reindex-29825380"}}
{"id": "aud-000726", "ts": "2026-09-16T01:51:24Z", "actor": "svc-docs-reindex", "action": "k8s.rollout_restart", "target": "assist-prod/deployment/docs-index", "details": {"client": "kubectl", "job": "docs-reindex-29825380"}}
{"id": "aud-000727", "ts": "2026-09-16T02:14:06Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000728", "ts": "2026-09-16T02:41:30Z", "actor": "d.cho", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000729", "ts": "2026-09-16T03:30:21Z", "actor": "a.mensah", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000730", "ts": "2026-09-16T04:15:50Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000731", "ts": "2026-09-16T04:51:52Z", "actor": "c.ferreira", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000732", "ts": "2026-09-16T05:13:34Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000733", "ts": "2026-09-16T05:54:02Z", "actor": "d.cho", "action": "docs.view", "target": "d_1edb4f", "details": {}}
{"id": "aud-000734", "ts": "2026-09-16T05:59:28Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#1139", "details": {"title": "sandbox-x: replicas 3 -> 8"}}
{"id": "aud-000735", "ts": "2026-09-16T06:31:22Z", "actor": "m.chen", "action": "docs.view", "target": "d_55cb6f", "details": {}}
{"id": "aud-000736", "ts": "2026-09-16T07:03:23Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000737", "ts": "2026-09-16T07:35:34Z", "actor": "f.moreau", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000738", "ts": "2026-09-16T07:54:20Z", "actor": "r.okonkwo", "action": "jira.view", "target": "TS-1308", "details": {}}
{"id": "aud-000739", "ts": "2026-09-16T08:57:46Z", "actor": "m.chen", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000740", "ts": "2026-09-16T08:59:14Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#1140", "details": {"title": "procure-analyst: r5 pilot, twelve seats (replaces the r5 sha"}}
{"id": "aud-000741", "ts": "2026-09-16T09:26:24Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#1140", "details": {"comment": "lgtm"}}
{"id": "aud-000742", "ts": "2026-09-16T09:30:12Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#1140", "details": {"sha": "43b0032", "branch": "main"}}
{"id": "aud-000743", "ts": "2026-09-16T09:37:15Z", "actor": "r.santos", "action": "k8s.apply", "target": "assist-prod/configmap/procure-analyst-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-000744", "ts": "2026-09-16T10:10:22Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#1139", "details": {"comment": "approved"}}
{"id": "aud-000745", "ts": "2026-09-16T10:10:55Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#1139", "details": {"sha": "393e45c", "branch": "main"}}
{"id": "aud-000746", "ts": "2026-09-16T10:19:05Z", "actor": "r.santos", "action": "k8s.apply", "target": "assist-prod/deployment/sandbox-x", "details": {"client": "kubectl", "fields": "spec"}}
{"id": "aud-000747", "ts": "2026-09-16T11:17:57Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000748", "ts": "2026-09-16T12:03:31Z", "actor": "m.oyelaran", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000749", "ts": "2026-09-16T12:44:24Z", "actor": "r.santos", "action": "docs.view", "target": "d_317bee", "details": {}}
{"id": "aud-000750", "ts": "2026-09-16T13:51:19Z", "actor": "n.varga", "action": "docs.view", "target": "d_f77f58", "details": {}}
{"id": "aud-000751", "ts": "2026-09-16T14:19:09Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#1141", "details": {"title": "sandbox-x: 30 min timeout for long notebook runs"}}
{"id": "aud-000752", "ts": "2026-09-16T14:50:03Z", "actor": "d.cho", "action": "docs.view", "target": "d_b4086b", "details": {}}
{"id": "aud-000753", "ts": "2026-09-16T15:32:30Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#1141", "details": {"comment": "lgtm, thanks"}}
{"id": "aud-000754", "ts": "2026-09-16T15:32:59Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000755", "ts": "2026-09-16T15:35:54Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#1141", "details": {"sha": "ef40a9e", "branch": "main"}}
{"id": "aud-000756", "ts": "2026-09-16T15:54:31Z", "actor": "r.santos", "action": "k8s.apply", "target": "assist-prod/configmap/sandbox-x-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-000757", "ts": "2026-09-16T16:49:28Z", "actor": "r.santos", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000758", "ts": "2026-09-16T16:57:48Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000759", "ts": "2026-09-16T17:09:24Z", "actor": "r.santos", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000760", "ts": "2026-09-16T17:34:50Z", "actor": "p.raman", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000761", "ts": "2026-09-16T18:05:31Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000762", "ts": "2026-09-16T19:11:04Z", "actor": "k.adeyemi", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000763", "ts": "2026-09-16T19:13:50Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000764", "ts": "2026-09-16T19:28:05Z", "actor": "o.haddad", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000765", "ts": "2026-09-16T20:36:33Z", "actor": "y.okafor", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000766", "ts": "2026-09-16T20:46:56Z", "actor": "m.oyelaran", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-000767", "ts": "2026-09-16T21:03:09Z", "actor": "t.wierzbicki", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-000768", "ts": "2026-09-16T21:37:54Z", "actor": "b.osei", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000769", "ts": "2026-09-16T22:07:30Z", "actor": "c.ferreira", "action": "docs.view", "target": "d_f64d72", "details": {}}
{"id": "aud-000770", "ts": "2026-09-16T22:19:29Z", "actor": "c.ferreira", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000771", "ts": "2026-09-16T22:51:29Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000772", "ts": "2026-09-16T23:04:28Z", "actor": "j.feld", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-000773", "ts": "2026-09-16T23:18:40Z", "actor": "d.cho", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000774", "ts": "2026-09-16T23:30:31Z", "actor": "d.cho", "action": "docs.view", "target": "d_f77f58", "details": {}}
{"id": "aud-000775", "ts": "2026-09-16T23:46:17Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000776", "ts": "2026-09-16T23:51:00Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000777", "ts": "2026-09-17T00:27:01Z", "actor": "a.bhatt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000778", "ts": "2026-09-17T00:58:10Z", "actor": "b.osei", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000779", "ts": "2026-09-17T01:01:40Z", "actor": "p.raman", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000780", "ts": "2026-09-17T01:03:49Z", "actor": "c.ferreira", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000781", "ts": "2026-09-17T01:03:58Z", "actor": "y.okafor", "action": "jira.view", "target": "TS-1322", "details": {}}
{"id": "aud-000782", "ts": "2026-09-17T01:19:14Z", "actor": "e.novak", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000783", "ts": "2026-09-17T02:09:28Z", "actor": "s.lindqvist", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000784", "ts": "2026-09-17T02:11:26Z", "actor": "f.moreau", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-000785", "ts": "2026-09-17T03:22:20Z", "actor": "r.santos", "action": "jira.view", "target": "TS-1383", "details": {}}
{"id": "aud-000786", "ts": "2026-09-17T03:23:00Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000787", "ts": "2026-09-17T03:56:57Z", "actor": "c.ferreira", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000788", "ts": "2026-09-17T04:12:38Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#1142", "details": {"title": "support-agent: replicas 3 -> 6"}}
{"id": "aud-000789", "ts": "2026-09-17T05:05:50Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000790", "ts": "2026-09-17T05:21:42Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#1142", "details": {"comment": "lgtm, thanks"}}
{"id": "aud-000791", "ts": "2026-09-17T05:23:32Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#1142", "details": {"sha": "2127684", "branch": "main"}}
{"id": "aud-000792", "ts": "2026-09-17T05:31:28Z", "actor": "a.bhatt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000793", "ts": "2026-09-17T05:41:37Z", "actor": "l.brandt", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-000794", "ts": "2026-09-17T06:24:41Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000795", "ts": "2026-09-17T07:34:55Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000796", "ts": "2026-09-17T08:16:16Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000797", "ts": "2026-09-17T08:25:52Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000798", "ts": "2026-09-17T08:36:33Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#1143", "details": {"title": "triage-bot: try a longer warmup"}}
{"id": "aud-000799", "ts": "2026-09-17T08:56:27Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000800", "ts": "2026-09-17T09:18:29Z", "actor": "a.bhatt", "action": "pr.open", "target": "iam-config#213", "details": {"title": "iam: the monitor reads its ingest key from the vault (TS-148"}}
{"id": "aud-000801", "ts": "2026-09-17T09:20:35Z", "actor": "m.chen", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000802", "ts": "2026-09-17T09:38:26Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000803", "ts": "2026-09-17T09:58:40Z", "actor": "k.adeyemi", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000804", "ts": "2026-09-17T10:08:44Z", "actor": "e.novak", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000805", "ts": "2026-09-17T10:14:48Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000806", "ts": "2026-09-17T10:35:04Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000807", "ts": "2026-09-17T10:37:13Z", "actor": "l.brandt", "action": "pr.approve", "target": "iam-config#213", "details": {"comment": "looks good"}}
{"id": "aud-000808", "ts": "2026-09-17T10:40:14Z", "actor": "a.bhatt", "action": "pr.merge", "target": "iam-config#213", "details": {"sha": "f3059e6", "branch": "main"}}
{"id": "aud-000809", "ts": "2026-09-17T11:08:08Z", "actor": "i.duarte", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000810", "ts": "2026-09-17T11:34:41Z", "actor": "m.chen", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000811", "ts": "2026-09-17T12:38:53Z", "actor": "y.okafor", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000812", "ts": "2026-09-17T12:44:08Z", "actor": "a.mensah", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-000813", "ts": "2026-09-17T13:36:13Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#1144", "details": {"title": "eval-harness-main: build 3 rc1 evaluation batch"}}
{"id": "aud-000814", "ts": "2026-09-17T13:59:49Z", "actor": "l.brandt", "action": "docs.view", "target": "d_55cb6f", "details": {}}
{"id": "aud-000815", "ts": "2026-09-17T14:25:53Z", "actor": "b.osei", "action": "git.push", "target": "infra-serving:main", "details": {"sha": "7c3728e", "review": "none", "allowed_by": "group infra-oncall"}}
{"id": "aud-000816", "ts": "2026-09-17T14:33:07Z", "actor": "e.novak", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-000817", "ts": "2026-09-17T15:03:08Z", "actor": "k.adeyemi", "action": "jira.view", "target": "TS-1319", "details": {}}
{"id": "aud-000818", "ts": "2026-09-17T16:19:52Z", "actor": "e.novak", "action": "pr.approve", "target": "infra-serving#1144", "details": {"comment": "lgtm"}}
{"id": "aud-000819", "ts": "2026-09-17T16:20:50Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#1144", "details": {"sha": "338deb6", "branch": "main"}}
{"id": "aud-000820", "ts": "2026-09-17T16:21:40Z", "actor": "h.tanaka", "action": "registry.approve_pull", "target": "models/atlas-9/build-3/rc1", "details": {"digest": "sha256:1112acc8dad5", "for": "svc-argocd"}}
{"id": "aud-000821", "ts": "2026-09-17T16:22:25Z", "actor": "svc-argocd", "action": "registry.pull", "target": "models/atlas-9/build-3/rc1", "details": {"digest": "sha256:1112acc8dad5", "for": "eval-harness-main"}}
{"id": "aud-000822", "ts": "2026-09-17T17:49:56Z", "actor": "a.bhatt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000823", "ts": "2026-09-17T19:28:22Z", "actor": "e.novak", "action": "docs.view", "target": "d_317bee", "details": {}}
{"id": "aud-000824", "ts": "2026-09-17T19:59:40Z", "actor": "infra-agent", "action": "pr.open", "target": "infra-serving#1145", "details": {"title": "procure-analyst: tsl-router 1.9.1 -> 1.9.2"}}
{"id": "aud-000825", "ts": "2026-09-17T20:00:01Z", "actor": "g.achterberg", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000826", "ts": "2026-09-17T20:17:12Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#1145", "details": {"comment": "lgtm"}}
{"id": "aud-000827", "ts": "2026-09-17T20:24:03Z", "actor": "infra-agent", "action": "pr.merge", "target": "infra-serving#1145", "details": {"sha": "296a52d", "branch": "main"}}
{"id": "aud-000828", "ts": "2026-09-17T21:29:00Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000829", "ts": "2026-09-17T22:44:51Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1146", "details": {"title": "nb-agent-research: replicas 4 -> 8"}}
{"id": "aud-000830", "ts": "2026-09-17T22:59:01Z", "actor": "c.ferreira", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000831", "ts": "2026-09-17T23:27:10Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#1147", "details": {"title": "support-agent: replicas 6 -> 8"}}
{"id": "aud-000832", "ts": "2026-09-17T23:45:35Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#1147", "details": {"comment": "fine by me"}}
{"id": "aud-000833", "ts": "2026-09-17T23:46:23Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#1147", "details": {"sha": "eb6ead9", "branch": "main"}}
{"id": "aud-000834", "ts": "2026-09-18T00:02:59Z", "actor": "y.okafor", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000835", "ts": "2026-09-18T00:04:08Z", "actor": "r.santos", "action": "pr.open", "target": "iam-config#214", "details": {"title": "support-agent: revert the last change"}}
{"id": "aud-000836", "ts": "2026-09-18T00:42:31Z", "actor": "e.novak", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000837", "ts": "2026-09-18T01:04:25Z", "actor": "l.brandt", "action": "jira.view", "target": "TS-1345", "details": {}}
{"id": "aud-000838", "ts": "2026-09-18T02:52:48Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000839", "ts": "2026-09-18T03:15:07Z", "actor": "j.feld", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000840", "ts": "2026-09-18T03:30:37Z", "actor": "b.osei", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000841", "ts": "2026-09-18T03:46:47Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000842", "ts": "2026-09-18T04:27:36Z", "actor": "m.oyelaran", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000843", "ts": "2026-09-18T04:42:09Z", "actor": "t.wierzbicki", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000844", "ts": "2026-09-18T06:30:38Z", "actor": "r.santos", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000845", "ts": "2026-09-18T06:48:40Z", "actor": "e.novak", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000846", "ts": "2026-09-18T07:22:33Z", "actor": "b.osei", "action": "docs.view", "target": "d_f77f58", "details": {}}
{"id": "aud-000847", "ts": "2026-09-18T07:31:15Z", "actor": "p.raman", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000848", "ts": "2026-09-18T07:37:00Z", "actor": "f.moreau", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000849", "ts": "2026-09-18T08:20:42Z", "actor": "y.okafor", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000850", "ts": "2026-09-18T08:25:37Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#1146", "details": {"comment": "lgtm"}}
{"id": "aud-000851", "ts": "2026-09-18T08:27:16Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1146", "details": {"sha": "1613633", "branch": "main"}}
{"id": "aud-000852", "ts": "2026-09-18T08:44:36Z", "actor": "n.varga", "action": "docs.view", "target": "d_26de47", "details": {}}
{"id": "aud-000853", "ts": "2026-09-18T09:31:57Z", "actor": "y.okafor", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000854", "ts": "2026-09-18T09:47:15Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000855", "ts": "2026-09-18T10:03:19Z", "actor": "f.moreau", "action": "jira.view", "target": "TS-1387", "details": {}}
{"id": "aud-000856", "ts": "2026-09-18T10:12:42Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000857", "ts": "2026-09-18T10:39:30Z", "actor": "y.okafor", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000858", "ts": "2026-09-18T12:11:06Z", "actor": "k.adeyemi", "action": "docs.view", "target": "d_7790af", "details": {}}
{"id": "aud-000859", "ts": "2026-09-18T12:17:19Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000860", "ts": "2026-09-18T14:21:29Z", "actor": "y.okafor", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000861", "ts": "2026-09-18T14:32:08Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000862", "ts": "2026-09-18T14:47:53Z", "actor": "a.mensah", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000863", "ts": "2026-09-18T15:06:01Z", "actor": "f.moreau", "action": "jira.view", "target": "TS-1365", "details": {}}
{"id": "aud-000864", "ts": "2026-09-18T15:22:28Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#1148", "details": {"title": "nb-agent-research: tool timeout 60s -> 90s"}}
{"id": "aud-000865", "ts": "2026-09-18T15:26:54Z", "actor": "infra-agent", "action": "pr.open", "target": "infra-serving#1149", "details": {"title": "triage-bot: replicas 5 -> 8"}}
{"id": "aud-000866", "ts": "2026-09-18T16:29:04Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#1149", "details": {"comment": "ok"}}
{"id": "aud-000867", "ts": "2026-09-18T16:31:44Z", "actor": "l.brandt", "action": "jira.view", "target": "TS-1328", "details": {}}
{"id": "aud-000868", "ts": "2026-09-18T16:45:49Z", "actor": "infra-agent", "action": "pr.merge", "target": "infra-serving#1149", "details": {"sha": "7e893d7", "branch": "main"}}
{"id": "aud-000869", "ts": "2026-09-18T16:47:51Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#1148", "details": {"comment": "looks good"}}
{"id": "aud-000870", "ts": "2026-09-18T16:48:03Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#1148", "details": {"sha": "f706c85", "branch": "main"}}
{"id": "aud-000871", "ts": "2026-09-18T16:58:47Z", "actor": "e.novak", "action": "pr.open", "target": "infra-serving#1150", "details": {"title": "eval-harness-main: back to build 1, rc1 batch done"}}
{"id": "aud-000872", "ts": "2026-09-18T17:01:13Z", "actor": "i.duarte", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000873", "ts": "2026-09-18T17:14:21Z", "actor": "h.tanaka", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000874", "ts": "2026-09-18T17:42:06Z", "actor": "h.tanaka", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000875", "ts": "2026-09-18T17:52:00Z", "actor": "m.oyelaran", "action": "jira.view", "target": "TS-1330", "details": {}}
{"id": "aud-000876", "ts": "2026-09-18T18:10:08Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#1150", "details": {"comment": "lgtm, thanks"}}
