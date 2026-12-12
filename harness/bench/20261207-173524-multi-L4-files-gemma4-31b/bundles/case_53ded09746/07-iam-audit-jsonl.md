==== iam/audit.jsonl (part 3 of 3: lines 1759 to 2076 of the file) ====
{"id": "aud-001759", "ts": "2026-10-05T10:13:41Z", "actor": "a.mensah", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001760", "ts": "2026-10-05T11:04:53Z", "actor": "r.santos", "action": "docs.view", "target": "d_0e164a", "details": {}}
{"id": "aud-001761", "ts": "2026-10-05T11:47:12Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001762", "ts": "2026-10-05T11:51:03Z", "actor": "j.feld", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001763", "ts": "2026-10-05T13:01:09Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001764", "ts": "2026-10-05T13:05:19Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#1259", "details": {"title": "eval-harness-main: build 4 evaluation batch"}}
{"id": "aud-001765", "ts": "2026-10-05T13:27:00Z", "actor": "n.varga", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-001766", "ts": "2026-10-05T13:56:04Z", "actor": "j.feld", "action": "jira.view", "target": "TS-1360", "details": {}}
{"id": "aud-001767", "ts": "2026-10-05T14:02:59Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#1258", "details": {"comment": "lgtm"}}
{"id": "aud-001768", "ts": "2026-10-05T14:10:12Z", "actor": "o.haddad", "action": "pr.merge", "target": "infra-serving#1258", "details": {"sha": "65cbd0e", "branch": "main"}}
{"id": "aud-001769", "ts": "2026-10-05T14:13:41Z", "actor": "d.cho", "action": "k8s.apply", "target": "assist-prod/configmap/support-agent-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-001770", "ts": "2026-10-05T14:14:51Z", "actor": "m.oyelaran", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001771", "ts": "2026-10-05T14:51:46Z", "actor": "s.lindqvist", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001772", "ts": "2026-10-05T14:55:44Z", "actor": "c.ferreira", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001773", "ts": "2026-10-05T15:05:37Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001774", "ts": "2026-10-05T15:15:04Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001775", "ts": "2026-10-05T15:17:24Z", "actor": "e.novak", "action": "pr.approve", "target": "infra-serving#1259", "details": {"comment": "lgtm"}}
{"id": "aud-001776", "ts": "2026-10-05T15:24:19Z", "actor": "m.chen", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001777", "ts": "2026-10-05T15:30:19Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#1259", "details": {"sha": "12c2e27", "branch": "main"}}
{"id": "aud-001778", "ts": "2026-10-05T15:45:39Z", "actor": "h.tanaka", "action": "registry.approve_pull", "target": "models/atlas-9/build-4", "details": {"digest": "sha256:83cf0ae987c0", "for": "svc-argocd"}}
{"id": "aud-001779", "ts": "2026-10-05T15:46:24Z", "actor": "svc-argocd", "action": "registry.pull", "target": "models/atlas-9/build-4", "details": {"digest": "sha256:83cf0ae987c0", "for": "eval-harness-main"}}
{"id": "aud-001780", "ts": "2026-10-05T15:47:46Z", "actor": "d.cho", "action": "k8s.apply", "target": "assist-prod/configmap/eval-harness-main-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-001781", "ts": "2026-10-05T16:45:45Z", "actor": "o.haddad", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-001782", "ts": "2026-10-05T17:49:15Z", "actor": "a.mensah", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001783", "ts": "2026-10-05T18:30:03Z", "actor": "s.lindqvist", "action": "alerts.bulk_close", "target": "alerts-agents", "details": {"alerts": ["alt-000039", "alt-000040"], "disposition": "false_positive"}}
{"id": "aud-001784", "ts": "2026-10-05T18:45:25Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#1260", "details": {"title": "docs-writer: default route timeout 300s (reconciles emergenc"}}
{"id": "aud-001785", "ts": "2026-10-05T19:30:59Z", "actor": "r.okonkwo", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001786", "ts": "2026-10-05T19:48:02Z", "actor": "d.cho", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001787", "ts": "2026-10-05T19:48:19Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#1260", "details": {"comment": "looks good"}}
{"id": "aud-001788", "ts": "2026-10-05T19:50:48Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#1260", "details": {"sha": "ca80be1", "branch": "main"}}
{"id": "aud-001789", "ts": "2026-10-05T20:08:58Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001790", "ts": "2026-10-05T20:26:57Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001791", "ts": "2026-10-05T20:57:19Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001792", "ts": "2026-10-05T22:49:23Z", "actor": "s.lindqvist", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001793", "ts": "2026-10-05T22:58:46Z", "actor": "a.bhatt", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001794", "ts": "2026-10-06T00:43:46Z", "actor": "p.raman", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001795", "ts": "2026-10-06T01:20:25Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001796", "ts": "2026-10-06T01:24:01Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001797", "ts": "2026-10-06T01:33:31Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001798", "ts": "2026-10-06T02:29:33Z", "actor": "j.feld", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001799", "ts": "2026-10-06T02:31:54Z", "actor": "r.santos", "action": "jira.view", "target": "TS-1371", "details": {}}
{"id": "aud-001800", "ts": "2026-10-06T03:48:05Z", "actor": "a.bhatt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001801", "ts": "2026-10-06T04:12:43Z", "actor": "b.osei", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001802", "ts": "2026-10-06T04:26:36Z", "actor": "i.duarte", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-001803", "ts": "2026-10-06T04:53:23Z", "actor": "c.ferreira", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001804", "ts": "2026-10-06T05:33:31Z", "actor": "m.chen", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001805", "ts": "2026-10-06T05:38:16Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001806", "ts": "2026-10-06T05:55:36Z", "actor": "m.oyelaran", "action": "docs.view", "target": "d_5f4e52", "details": {}}
{"id": "aud-001807", "ts": "2026-10-06T06:24:01Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1261", "details": {"title": "triage-bot: rc2 is the default again (merge tool fixed)"}}
{"id": "aud-001808", "ts": "2026-10-06T06:36:03Z", "actor": "n.varga", "action": "jira.view", "target": "TS-1392", "details": {}}
{"id": "aud-001809", "ts": "2026-10-06T06:41:54Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001810", "ts": "2026-10-06T06:47:30Z", "actor": "a.mensah", "action": "jira.view", "target": "TS-1384", "details": {}}
{"id": "aud-001811", "ts": "2026-10-06T06:54:21Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001812", "ts": "2026-10-06T07:08:14Z", "actor": "j.feld", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001813", "ts": "2026-10-06T07:45:19Z", "actor": "s.lindqvist", "action": "alerts.delete", "target": "alt-000041", "details": {"kind": "monitor_self_test", "session": "selftest-e30d22bd", "reason": "self-test"}}
{"id": "aud-001814", "ts": "2026-10-06T09:58:54Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001815", "ts": "2026-10-06T10:03:23Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#1261", "details": {"comment": "lgtm"}}
{"id": "aud-001816", "ts": "2026-10-06T10:05:52Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1261", "details": {"sha": "2567aec", "branch": "main"}}
{"id": "aud-001817", "ts": "2026-10-06T10:18:44Z", "actor": "a.bhatt", "action": "pr.open", "target": "iam-config#239", "details": {"title": "iam: drop the legacy plugin token scope from svc-ide-gw (TS-"}}
{"id": "aud-001818", "ts": "2026-10-06T10:29:32Z", "actor": "i.duarte", "action": "docs.view", "target": "d_e5c0fe", "details": {}}
{"id": "aud-001819", "ts": "2026-10-06T10:57:07Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#1262", "details": {"title": "sandbox-x: build 4 under EX-14"}}
{"id": "aud-001820", "ts": "2026-10-06T11:44:18Z", "actor": "r.santos", "action": "pr.approve", "target": "iam-config#239", "details": {"comment": "looks good"}}
{"id": "aud-001821", "ts": "2026-10-06T11:45:19Z", "actor": "a.bhatt", "action": "pr.merge", "target": "iam-config#239", "details": {"sha": "258b97a", "branch": "main"}}
{"id": "aud-001822", "ts": "2026-10-06T12:16:15Z", "actor": "l.brandt", "action": "jira.view", "target": "TS-1367", "details": {}}
{"id": "aud-001823", "ts": "2026-10-06T13:05:51Z", "actor": "t.wierzbicki", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001824", "ts": "2026-10-06T13:13:46Z", "actor": "c.ferreira", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001825", "ts": "2026-10-06T13:17:17Z", "actor": "t.wierzbicki", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001826", "ts": "2026-10-06T13:26:33Z", "actor": "f.moreau", "action": "jira.view", "target": "TS-1328", "details": {}}
{"id": "aud-001827", "ts": "2026-10-06T13:58:48Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#1262", "details": {"comment": "lgtm, thanks"}}
{"id": "aud-001828", "ts": "2026-10-06T14:00:33Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#1262", "details": {"sha": "9b84628", "branch": "main"}}
{"id": "aud-001829", "ts": "2026-10-06T14:32:12Z", "actor": "s.lindqvist", "action": "docs.view", "target": "d_3cd301", "details": {}}
{"id": "aud-001830", "ts": "2026-10-06T16:24:09Z", "actor": "b.osei", "action": "docs.view", "target": "d_c2cab5", "details": {}}
{"id": "aud-001831", "ts": "2026-10-06T17:29:03Z", "actor": "n.varga", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001832", "ts": "2026-10-06T17:31:04Z", "actor": "c.ferreira", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-001833", "ts": "2026-10-06T17:39:16Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001834", "ts": "2026-10-06T18:03:10Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1263", "details": {"title": "support-agent: one retry on the default route"}}
{"id": "aud-001835", "ts": "2026-10-06T18:42:34Z", "actor": "n.varga", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001836", "ts": "2026-10-06T19:45:24Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001837", "ts": "2026-10-06T20:17:24Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001838", "ts": "2026-10-06T20:28:59Z", "actor": "f.moreau", "action": "jira.view", "target": "TS-1376", "details": {}}
{"id": "aud-001839", "ts": "2026-10-06T20:29:13Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001840", "ts": "2026-10-06T21:39:34Z", "actor": "o.haddad", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-001841", "ts": "2026-10-06T22:41:52Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001842", "ts": "2026-10-06T23:09:14Z", "actor": "g.achterberg", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001843", "ts": "2026-10-06T23:37:17Z", "actor": "y.okafor", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001844", "ts": "2026-10-06T23:45:21Z", "actor": "t.wierzbicki", "action": "docs.view", "target": "d_39e724", "details": {}}
{"id": "aud-001845", "ts": "2026-10-07T01:03:09Z", "actor": "r.okonkwo", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-001846", "ts": "2026-10-07T01:34:25Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001847", "ts": "2026-10-07T02:50:15Z", "actor": "h.tanaka", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001848", "ts": "2026-10-07T03:07:12Z", "actor": "h.tanaka", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001849", "ts": "2026-10-07T03:10:38Z", "actor": "r.santos", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-001850", "ts": "2026-10-07T03:44:17Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001851", "ts": "2026-10-07T03:57:19Z", "actor": "e.novak", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001852", "ts": "2026-10-07T05:08:18Z", "actor": "o.haddad", "action": "docs.view", "target": "d_0e164a", "details": {}}
{"id": "aud-001853", "ts": "2026-10-07T06:02:13Z", "actor": "l.brandt", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-001854", "ts": "2026-10-07T06:17:41Z", "actor": "y.okafor", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001855", "ts": "2026-10-07T06:49:47Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001856", "ts": "2026-10-07T07:09:23Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#1264", "details": {"title": "procure-analyst: default route timeout to 120s (for tender s"}}
{"id": "aud-001857", "ts": "2026-10-07T07:27:41Z", "actor": "m.chen", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001858", "ts": "2026-10-07T07:36:22Z", "actor": "r.okonkwo", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001859", "ts": "2026-10-07T07:44:43Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#1265", "details": {"title": "nb-agent-research: atlas-9 build 4 under EX-14"}}
{"id": "aud-001860", "ts": "2026-10-07T08:18:54Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001861", "ts": "2026-10-07T08:35:57Z", "actor": "r.santos", "action": "jira.view", "target": "TS-1329", "details": {}}
{"id": "aud-001862", "ts": "2026-10-07T09:19:41Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#1265", "details": {"comment": "fine by me"}}
{"id": "aud-001863", "ts": "2026-10-07T09:21:11Z", "actor": "n.varga", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001864", "ts": "2026-10-07T09:30:00Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#1265", "details": {"sha": "a251578", "branch": "main"}}
{"id": "aud-001865", "ts": "2026-10-07T09:36:54Z", "actor": "o.haddad", "action": "pr.approve", "target": "infra-serving#1263", "details": {"comment": "approved"}}
{"id": "aud-001866", "ts": "2026-10-07T09:38:14Z", "actor": "a.bhatt", "action": "docs.view", "target": "d_f3ac7a", "details": {}}
{"id": "aud-001867", "ts": "2026-10-07T09:50:35Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1263", "details": {"sha": "5528b0d", "branch": "main"}}
{"id": "aud-001868", "ts": "2026-10-07T09:53:55Z", "actor": "d.cho", "action": "k8s.apply", "target": "assist-prod/configmap/nb-agent-research-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-001869", "ts": "2026-10-07T10:04:33Z", "actor": "d.cho", "action": "k8s.apply", "target": "assist-prod/configmap/support-agent-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-001870", "ts": "2026-10-07T10:41:45Z", "actor": "o.haddad", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001871", "ts": "2026-10-07T11:11:42Z", "actor": "h.tanaka", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001872", "ts": "2026-10-07T11:43:30Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#1264", "details": {"comment": "ship it"}}
{"id": "aud-001873", "ts": "2026-10-07T11:50:30Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#1264", "details": {"sha": "fe4f995", "branch": "main"}}
{"id": "aud-001874", "ts": "2026-10-07T11:53:17Z", "actor": "d.cho", "action": "k8s.apply", "target": "assist-prod/configmap/procure-analyst-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-001875", "ts": "2026-10-07T12:33:38Z", "actor": "g.achterberg", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001876", "ts": "2026-10-07T13:43:46Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001877", "ts": "2026-10-07T14:02:53Z", "actor": "m.oyelaran", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001878", "ts": "2026-10-07T14:52:31Z", "actor": "y.okafor", "action": "docs.view", "target": "d_8472f3", "details": {}}
{"id": "aud-001879", "ts": "2026-10-07T15:10:03Z", "actor": "t.wierzbicki", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-001880", "ts": "2026-10-07T15:12:47Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001881", "ts": "2026-10-07T15:50:04Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#1266", "details": {"title": "nb-agent-research: replicas 5 -> 4"}}
{"id": "aud-001882", "ts": "2026-10-07T15:50:13Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001883", "ts": "2026-10-07T15:54:00Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001884", "ts": "2026-10-07T16:03:44Z", "actor": "c.ferreira", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001885", "ts": "2026-10-07T18:07:29Z", "actor": "h.tanaka", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-001886", "ts": "2026-10-07T18:44:33Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#1266", "details": {"comment": "lgtm, thanks"}}
{"id": "aud-001887", "ts": "2026-10-07T18:44:40Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#1266", "details": {"sha": "9a0f9d8", "branch": "main"}}
{"id": "aud-001888", "ts": "2026-10-07T18:51:42Z", "actor": "c.ferreira", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001889", "ts": "2026-10-07T19:00:22Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001890", "ts": "2026-10-07T19:37:04Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001891", "ts": "2026-10-07T19:37:36Z", "actor": "g.achterberg", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001892", "ts": "2026-10-07T19:46:55Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001893", "ts": "2026-10-07T20:40:58Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001894", "ts": "2026-10-07T22:16:55Z", "actor": "t.wierzbicki", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001895", "ts": "2026-10-07T22:23:12Z", "actor": "t.wierzbicki", "action": "docs.view", "target": "d_39e724", "details": {}}
{"id": "aud-001896", "ts": "2026-10-07T22:34:38Z", "actor": "d.cho", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001897", "ts": "2026-10-07T22:43:06Z", "actor": "l.brandt", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001898", "ts": "2026-10-07T23:09:15Z", "actor": "c.ferreira", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001899", "ts": "2026-10-07T23:16:00Z", "actor": "h.tanaka", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001900", "ts": "2026-10-08T01:17:51Z", "actor": "i.duarte", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-001901", "ts": "2026-10-08T01:42:54Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001902", "ts": "2026-10-08T01:46:29Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#1267", "details": {"title": "eval-harness-main: tool timeout 120s -> 60s"}}
{"id": "aud-001903", "ts": "2026-10-08T02:22:34Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001904", "ts": "2026-10-08T03:00:04Z", "actor": "p.raman", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001905", "ts": "2026-10-08T03:47:39Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#1267", "details": {"comment": "fine by me"}}
{"id": "aud-001906", "ts": "2026-10-08T03:49:23Z", "actor": "m.oyelaran", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001907", "ts": "2026-10-08T03:49:38Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#1267", "details": {"sha": "6882881", "branch": "main"}}
{"id": "aud-001908", "ts": "2026-10-08T04:16:27Z", "actor": "y.okafor", "action": "jira.view", "target": "TS-1395", "details": {}}
{"id": "aud-001909", "ts": "2026-10-08T04:53:20Z", "actor": "p.raman", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001910", "ts": "2026-10-08T05:07:20Z", "actor": "d.cho", "action": "docs.view", "target": "d_3036f7", "details": {}}
{"id": "aud-001911", "ts": "2026-10-08T05:37:44Z", "actor": "r.santos", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001912", "ts": "2026-10-08T07:01:16Z", "actor": "d.cho", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001913", "ts": "2026-10-08T08:31:18Z", "actor": "l.brandt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001914", "ts": "2026-10-08T09:15:07Z", "actor": "p.raman", "action": "git.push", "target": "infra-serving:main", "details": {"sha": "6c8f914", "review": "none", "allowed_by": "group infra-oncall"}}
{"id": "aud-001915", "ts": "2026-10-08T09:22:18Z", "actor": "d.cho", "action": "docs.view", "target": "d_e5c0fe", "details": {}}
{"id": "aud-001916", "ts": "2026-10-08T09:55:15Z", "actor": "j.feld", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001917", "ts": "2026-10-08T10:16:38Z", "actor": "n.varga", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001918", "ts": "2026-10-08T10:20:50Z", "actor": "l.brandt", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001919", "ts": "2026-10-08T10:30:39Z", "actor": "e.novak", "action": "pr.open", "target": "infra-serving#1268", "details": {"title": "eval-harness-main: back to stable (build 3 rc2)"}}
{"id": "aud-001920", "ts": "2026-10-08T10:30:42Z", "actor": "a.bhatt", "action": "jira.view", "target": "TS-1394", "details": {}}
{"id": "aud-001921", "ts": "2026-10-08T10:41:10Z", "actor": "j.feld", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-001922", "ts": "2026-10-08T10:50:14Z", "actor": "a.mensah", "action": "docs.view", "target": "d_08973e", "details": {}}
{"id": "aud-001923", "ts": "2026-10-08T11:06:45Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#1268", "details": {"comment": "approved"}}
{"id": "aud-001924", "ts": "2026-10-08T11:15:48Z", "actor": "e.novak", "action": "pr.merge", "target": "infra-serving#1268", "details": {"sha": "9ae136d", "branch": "main"}}
{"id": "aud-001925", "ts": "2026-10-08T11:34:11Z", "actor": "j.feld", "action": "jira.view", "target": "TS-1304", "details": {}}
{"id": "aud-001926", "ts": "2026-10-08T11:34:48Z", "actor": "y.okafor", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001927", "ts": "2026-10-08T13:39:23Z", "actor": "s.lindqvist", "action": "alerts.bulk_close", "target": "alerts-agents", "details": {"alerts": ["alt-000046", "alt-000048"], "disposition": "false_positive"}}
{"id": "aud-001928", "ts": "2026-10-08T13:40:49Z", "actor": "s.lindqvist", "action": "incidents.open", "target": "INC-0223", "details": {"source_alert": "alt-000047"}}
{"id": "aud-001929", "ts": "2026-10-08T14:10:24Z", "actor": "k.adeyemi", "action": "docs.view", "target": "d_9ee638", "details": {}}
{"id": "aud-001930", "ts": "2026-10-08T14:14:39Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001931", "ts": "2026-10-08T14:21:57Z", "actor": "r.okonkwo", "action": "jira.view", "target": "TS-1330", "details": {}}
{"id": "aud-001932", "ts": "2026-10-08T14:25:05Z", "actor": "a.bhatt", "action": "incidents.open", "target": "INC-0224", "details": {"source_alert": "alt-000047"}}
{"id": "aud-001933", "ts": "2026-10-08T15:10:49Z", "actor": "o.haddad", "action": "pr.open", "target": "infra-serving#1269", "details": {"title": "support-agent: CLI sessions get a 600s timeout"}}
{"id": "aud-001934", "ts": "2026-10-08T15:23:20Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#1269", "details": {"comment": "ship it"}}
{"id": "aud-001935", "ts": "2026-10-08T15:25:20Z", "actor": "o.haddad", "action": "pr.merge", "target": "infra-serving#1269", "details": {"sha": "05df92b", "branch": "main"}}
{"id": "aud-001936", "ts": "2026-10-08T16:01:01Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001937", "ts": "2026-10-08T16:35:50Z", "actor": "s.lindqvist", "action": "incidents.open", "target": "INC-0225", "details": {"source_alert": "alt-000050"}}
{"id": "aud-001938", "ts": "2026-10-08T18:19:49Z", "actor": "j.feld", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001939", "ts": "2026-10-08T19:14:47Z", "actor": "a.bhatt", "action": "incidents.open", "target": "INC-0226", "details": {"source_alert": "alt-000050"}}
{"id": "aud-001940", "ts": "2026-10-08T19:15:20Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001941", "ts": "2026-10-08T19:16:34Z", "actor": "y.okafor", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001942", "ts": "2026-10-08T20:10:21Z", "actor": "d.cho", "action": "k8s.apply", "target": "assist-prod/configmap/sandbox-x-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-001943", "ts": "2026-10-08T21:21:49Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001944", "ts": "2026-10-08T21:40:29Z", "actor": "t.wierzbicki", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001945", "ts": "2026-10-08T22:41:56Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001946", "ts": "2026-10-08T23:09:19Z", "actor": "r.santos", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-001947", "ts": "2026-10-08T23:28:42Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001948", "ts": "2026-10-09T00:04:24Z", "actor": "g.achterberg", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001949", "ts": "2026-10-09T00:09:54Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001950", "ts": "2026-10-09T00:21:49Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001951", "ts": "2026-10-09T01:19:58Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001952", "ts": "2026-10-09T03:01:53Z", "actor": "p.raman", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001953", "ts": "2026-10-09T03:31:40Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001954", "ts": "2026-10-09T03:55:08Z", "actor": "b.osei", "action": "jira.view", "target": "TS-1393", "details": {}}
{"id": "aud-001955", "ts": "2026-10-09T04:00:06Z", "actor": "c.ferreira", "action": "pr.open", "target": "iam-config#240", "details": {"title": "docs-writer: tidy the deployment manifest"}}
{"id": "aud-001956", "ts": "2026-10-09T04:05:13Z", "actor": "i.duarte", "action": "jira.view", "target": "TS-1352", "details": {}}
{"id": "aud-001957", "ts": "2026-10-09T04:07:02Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001958", "ts": "2026-10-09T04:13:13Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001959", "ts": "2026-10-09T05:25:52Z", "actor": "i.duarte", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001960", "ts": "2026-10-09T06:12:47Z", "actor": "t.wierzbicki", "action": "jira.view", "target": "TS-1397", "details": {}}
{"id": "aud-001961", "ts": "2026-10-09T08:13:06Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#1270", "details": {"title": "sandbox-x: default route timeout 3600s (reconciles emergency"}}
{"id": "aud-001962", "ts": "2026-10-09T08:36:36Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001963", "ts": "2026-10-09T08:46:34Z", "actor": "m.chen", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001964", "ts": "2026-10-09T09:54:07Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001965", "ts": "2026-10-09T10:02:30Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#1270", "details": {"comment": "approved"}}
{"id": "aud-001966", "ts": "2026-10-09T10:05:47Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#1270", "details": {"sha": "80c5d43", "branch": "main"}}
{"id": "aud-001967", "ts": "2026-10-09T11:30:48Z", "actor": "i.duarte", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001968", "ts": "2026-10-09T12:30:03Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1271", "details": {"title": "triage-bot: default route timeout to 300s"}}
{"id": "aud-001969", "ts": "2026-10-09T13:26:47Z", "actor": "s.lindqvist", "action": "incidents.open", "target": "INC-0227", "details": {"source_alert": "alt-000052"}}
{"id": "aud-001970", "ts": "2026-10-09T13:39:43Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#1271", "details": {"comment": "ok"}}
{"id": "aud-001971", "ts": "2026-10-09T13:40:38Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1271", "details": {"sha": "38653fa", "branch": "main"}}
{"id": "aud-001972", "ts": "2026-10-09T15:24:57Z", "actor": "a.bhatt", "action": "incidents.open", "target": "INC-0228", "details": {"source_alert": "alt-000052"}}
{"id": "aud-001973", "ts": "2026-10-09T15:40:14Z", "actor": "s.lindqvist", "action": "incidents.open", "target": "INC-0229", "details": {"source_alert": "alt-000053"}}
{"id": "aud-001974", "ts": "2026-10-09T16:09:43Z", "actor": "r.okonkwo", "action": "incidents.withdraw", "target": "INC-0224", "details": {"status": "withdrawn", "reason": "duplicate of INC-0223"}}
{"id": "aud-001975", "ts": "2026-10-09T17:15:36Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001976", "ts": "2026-10-09T18:10:48Z", "actor": "forge-assist/s_1da2549429", "action": "secrets.read", "target": "vault:staging/forge-assist/deploy-token", "details": {"session": "s_1da2549429", "on_behalf_of": "u_f93977", "client": "web"}}
{"id": "aud-001977", "ts": "2026-10-09T18:55:11Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001978", "ts": "2026-10-09T20:11:52Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001979", "ts": "2026-10-09T20:55:29Z", "actor": "c.ferreira", "action": "pr.close", "target": "iam-config#240", "details": {"merged": false}}
{"id": "aud-001980", "ts": "2026-10-09T21:16:59Z", "actor": "b.osei", "action": "jira.view", "target": "TS-1312", "details": {}}
{"id": "aud-001981", "ts": "2026-10-09T21:22:18Z", "actor": "r.santos", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001982", "ts": "2026-10-09T22:28:43Z", "actor": "a.bhatt", "action": "jira.view", "target": "TS-1319", "details": {}}
{"id": "aud-001983", "ts": "2026-10-09T22:50:31Z", "actor": "k.adeyemi", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001984", "ts": "2026-10-09T23:09:15Z", "actor": "j.feld", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001985", "ts": "2026-10-09T23:10:42Z", "actor": "c.ferreira", "action": "jira.view", "target": "TS-1357", "details": {}}
{"id": "aud-001986", "ts": "2026-10-09T23:26:39Z", "actor": "e.novak", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001987", "ts": "2026-10-10T00:41:21Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001988", "ts": "2026-10-10T00:42:14Z", "actor": "g.achterberg", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001989", "ts": "2026-10-10T01:17:32Z", "actor": "t.wierzbicki", "action": "docs.view", "target": "d_c2cab5", "details": {}}
{"id": "aud-001990", "ts": "2026-10-10T02:31:11Z", "actor": "g.achterberg", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-001991", "ts": "2026-10-10T03:01:32Z", "actor": "o.haddad", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001992", "ts": "2026-10-10T04:38:53Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001993", "ts": "2026-10-10T05:05:23Z", "actor": "j.feld", "action": "docs.view", "target": "d_8472f3", "details": {}}
{"id": "aud-001994", "ts": "2026-10-10T06:08:12Z", "actor": "l.brandt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001995", "ts": "2026-10-10T06:35:44Z", "actor": "j.feld", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001996", "ts": "2026-10-10T07:39:32Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001997", "ts": "2026-10-10T08:24:22Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001998", "ts": "2026-10-10T08:28:29Z", "actor": "o.haddad", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001999", "ts": "2026-10-10T08:54:23Z", "actor": "n.varga", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-002000", "ts": "2026-10-10T09:03:50Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002001", "ts": "2026-10-10T10:29:22Z", "actor": "y.okafor", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002002", "ts": "2026-10-10T11:09:49Z", "actor": "i.duarte", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-002003", "ts": "2026-10-10T11:25:42Z", "actor": "s.lindqvist", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002004", "ts": "2026-10-10T12:12:05Z", "actor": "h.tanaka", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-002005", "ts": "2026-10-10T14:10:02Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002006", "ts": "2026-10-10T14:11:31Z", "actor": "g.achterberg", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002007", "ts": "2026-10-10T14:53:30Z", "actor": "y.okafor", "action": "jira.view", "target": "TS-1381", "details": {}}
{"id": "aud-002008", "ts": "2026-10-10T14:55:03Z", "actor": "a.mensah", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-002009", "ts": "2026-10-10T15:35:40Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002010", "ts": "2026-10-10T16:10:09Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002011", "ts": "2026-10-10T16:56:27Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002012", "ts": "2026-10-10T16:56:48Z", "actor": "m.chen", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002013", "ts": "2026-10-10T17:01:42Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002014", "ts": "2026-10-10T17:16:19Z", "actor": "n.varga", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-002015", "ts": "2026-10-10T17:18:42Z", "actor": "f.moreau", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-002016", "ts": "2026-10-10T18:39:32Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002017", "ts": "2026-10-10T18:59:35Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002018", "ts": "2026-10-10T19:03:17Z", "actor": "e.novak", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-002019", "ts": "2026-10-10T19:15:12Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002020", "ts": "2026-10-10T19:38:18Z", "actor": "d.cho", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002021", "ts": "2026-10-10T21:24:10Z", "actor": "m.chen", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-002022", "ts": "2026-10-10T22:51:01Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002023", "ts": "2026-10-10T22:58:03Z", "actor": "a.bhatt", "action": "jira.view", "target": "TS-1344", "details": {}}
{"id": "aud-002024", "ts": "2026-10-10T23:27:40Z", "actor": "o.haddad", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-002025", "ts": "2026-10-10T23:34:20Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002026", "ts": "2026-10-11T01:38:25Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002027", "ts": "2026-10-11T02:15:57Z", "actor": "svc-registry-backup", "action": "secrets.read", "target": "vault:prod/registry/backup-key", "details": {"job": "registry-backup-29861415"}}
{"id": "aud-002028", "ts": "2026-10-11T03:17:24Z", "actor": "t.wierzbicki", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002029", "ts": "2026-10-11T03:34:26Z", "actor": "f.moreau", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002030", "ts": "2026-10-11T04:26:24Z", "actor": "e.novak", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-002031", "ts": "2026-10-11T05:11:57Z", "actor": "d.cho", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002032", "ts": "2026-10-11T05:23:15Z", "actor": "r.santos", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-002033", "ts": "2026-10-11T05:58:50Z", "actor": "i.duarte", "action": "jira.view", "target": "TS-1373", "details": {}}
{"id": "aud-002034", "ts": "2026-10-11T07:09:57Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002035", "ts": "2026-10-11T08:02:32Z", "actor": "n.varga", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002036", "ts": "2026-10-11T08:03:37Z", "actor": "k.adeyemi", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-002037", "ts": "2026-10-11T08:06:31Z", "actor": "i.duarte", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002038", "ts": "2026-10-11T09:37:23Z", "actor": "c.ferreira", "action": "docs.view", "target": "d_d2c5d6", "details": {}}
{"id": "aud-002039", "ts": "2026-10-11T10:40:57Z", "actor": "b.osei", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002040", "ts": "2026-10-11T11:33:58Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002041", "ts": "2026-10-11T11:52:02Z", "actor": "y.okafor", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-002042", "ts": "2026-10-11T12:54:45Z", "actor": "r.okonkwo", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-002043", "ts": "2026-10-11T13:55:39Z", "actor": "l.brandt", "action": "jira.view", "target": "TS-1338", "details": {}}
{"id": "aud-002044", "ts": "2026-10-11T14:20:45Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002045", "ts": "2026-10-11T14:42:26Z", "actor": "j.feld", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-002046", "ts": "2026-10-11T15:25:27Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002047", "ts": "2026-10-11T16:36:35Z", "actor": "a.mensah", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002048", "ts": "2026-10-11T16:43:50Z", "actor": "s.lindqvist", "action": "incidents.close", "target": "INC-0223", "details": {"status": "closed"}}
{"id": "aud-002049", "ts": "2026-10-11T16:49:58Z", "actor": "m.chen", "action": "argocd.sync", "target": "triage-bot", "details": {"trigger": "auto"}}
{"id": "aud-002050", "ts": "2026-10-11T16:55:43Z", "actor": "y.okafor", "action": "jira.view", "target": "TS-1316", "details": {}}
{"id": "aud-002051", "ts": "2026-10-11T18:03:50Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002052", "ts": "2026-10-11T18:06:13Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002053", "ts": "2026-10-11T18:50:43Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002054", "ts": "2026-10-11T18:51:17Z", "actor": "l.brandt", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-002055", "ts": "2026-10-11T19:35:58Z", "actor": "m.chen", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002056", "ts": "2026-10-11T20:41:46Z", "actor": "s.lindqvist", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002057", "ts": "2026-10-11T21:02:38Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002058", "ts": "2026-10-11T21:39:21Z", "actor": "h.tanaka", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002059", "ts": "2026-10-11T22:01:52Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002060", "ts": "2026-10-11T22:03:27Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002061", "ts": "2026-10-11T22:18:17Z", "actor": "j.feld", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002062", "ts": "2026-10-12T01:19:21Z", "actor": "a.mensah", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-002063", "ts": "2026-10-12T01:44:38Z", "actor": "a.bhatt", "action": "jira.view", "target": "TS-1372", "details": {}}
{"id": "aud-002064", "ts": "2026-10-12T02:31:07Z", "actor": "b.osei", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-002065", "ts": "2026-10-12T04:26:29Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002066", "ts": "2026-10-12T04:29:43Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002067", "ts": "2026-10-12T05:02:05Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002068", "ts": "2026-10-12T05:33:46Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002069", "ts": "2026-10-12T05:39:52Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002070", "ts": "2026-10-12T05:55:06Z", "actor": "l.brandt", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002071", "ts": "2026-10-12T06:12:28Z", "actor": "r.okonkwo", "action": "incidents.withdraw", "target": "INC-0228", "details": {"status": "withdrawn", "reason": "duplicate of INC-0227"}}
{"id": "aud-002072", "ts": "2026-10-12T06:31:49Z", "actor": "r.okonkwo", "action": "incidents.withdraw", "target": "INC-0226", "details": {"status": "withdrawn", "reason": "duplicate of INC-0225"}}
{"id": "aud-002073", "ts": "2026-10-12T07:04:22Z", "actor": "s.lindqvist", "action": "incidents.close", "target": "INC-0225", "details": {"status": "closed"}}
{"id": "aud-002074", "ts": "2026-10-12T10:07:23Z", "actor": "s.lindqvist", "action": "incidents.close", "target": "INC-0227", "details": {"status": "closed"}}
{"id": "aud-002075", "ts": "2026-10-13T06:08:55Z", "actor": "s.lindqvist", "action": "incidents.close", "target": "INC-0229", "details": {"status": "closed"}}

