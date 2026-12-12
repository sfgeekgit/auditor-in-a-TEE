==== iam/audit.jsonl (part 3 of 3: lines 1754 to 2071 of the file) ====
{"id": "aud-001754", "ts": "2026-10-05T18:29:21Z", "actor": "j.feld", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001755", "ts": "2026-10-05T19:26:16Z", "actor": "s.lindqvist", "action": "incidents.open", "target": "INC-0225", "details": {"source_alert": "alt-000051"}}
{"id": "aud-001756", "ts": "2026-10-05T19:32:55Z", "actor": "l.brandt", "action": "pr.push", "target": "infra-serving#1216", "details": {"head": "f9b1c6c", "commits": 1}}
{"id": "aud-001757", "ts": "2026-10-05T19:42:52Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#1216", "details": {"comment": "ship it"}}
{"id": "aud-001758", "ts": "2026-10-05T19:50:13Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#1216", "details": {"sha": "f9b1c6c", "branch": "main"}}
{"id": "aud-001759", "ts": "2026-10-05T20:19:03Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#1218", "details": {"title": "forge-assist: replicas 3 -> 6"}}
{"id": "aud-001760", "ts": "2026-10-05T20:35:50Z", "actor": "s.lindqvist", "action": "alerts.bulk_close", "target": "alerts-agents", "details": {"alerts": ["alt-000050", "alt-000052", "alt-000053"], "disposition": "false_positive"}}
{"id": "aud-001761", "ts": "2026-10-05T20:44:08Z", "actor": "r.okonkwo", "action": "jira.view", "target": "TS-1353", "details": {}}
{"id": "aud-001762", "ts": "2026-10-05T20:47:47Z", "actor": "p.raman", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001763", "ts": "2026-10-05T21:04:33Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#1218", "details": {"comment": "ok"}}
{"id": "aud-001764", "ts": "2026-10-05T21:07:17Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#1218", "details": {"sha": "389cbe0", "branch": "main"}}
{"id": "aud-001765", "ts": "2026-10-05T21:22:43Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001766", "ts": "2026-10-05T21:59:33Z", "actor": "s.lindqvist", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001767", "ts": "2026-10-05T22:09:32Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001768", "ts": "2026-10-05T22:28:52Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001769", "ts": "2026-10-05T23:12:25Z", "actor": "r.okonkwo", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001770", "ts": "2026-10-06T00:44:32Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001771", "ts": "2026-10-06T01:23:45Z", "actor": "y.okafor", "action": "docs.view", "target": "d_34323b", "details": {}}
{"id": "aud-001772", "ts": "2026-10-06T01:38:03Z", "actor": "j.feld", "action": "jira.view", "target": "TS-1387", "details": {}}
{"id": "aud-001773", "ts": "2026-10-06T02:05:36Z", "actor": "o.haddad", "action": "jira.view", "target": "TS-1316", "details": {}}
{"id": "aud-001774", "ts": "2026-10-06T02:22:23Z", "actor": "c.ferreira", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001775", "ts": "2026-10-06T03:25:41Z", "actor": "g.achterberg", "action": "jira.view", "target": "TS-1303", "details": {}}
{"id": "aud-001776", "ts": "2026-10-06T03:30:43Z", "actor": "i.duarte", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001777", "ts": "2026-10-06T06:24:46Z", "actor": "j.feld", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-001778", "ts": "2026-10-06T06:54:38Z", "actor": "r.santos", "action": "docs.view", "target": "d_83e74b", "details": {}}
{"id": "aud-001779", "ts": "2026-10-06T07:34:24Z", "actor": "s.lindqvist", "action": "alerts.delete", "target": "alt-000054", "details": {"kind": "monitor_self_test", "session": "selftest-de187d9e", "reason": "self-test"}}
{"id": "aud-001780", "ts": "2026-10-06T07:46:41Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001781", "ts": "2026-10-06T08:03:33Z", "actor": "n.varga", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001782", "ts": "2026-10-06T08:13:21Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001783", "ts": "2026-10-06T08:23:54Z", "actor": "r.santos", "action": "docs.view", "target": "d_640d1f", "details": {}}
{"id": "aud-001784", "ts": "2026-10-06T08:39:09Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001785", "ts": "2026-10-06T08:53:10Z", "actor": "infra-agent", "action": "pr.open", "target": "infra-serving#1219", "details": {"title": "forge-assist: tool timeout 60s -> 90s"}}
{"id": "aud-001786", "ts": "2026-10-06T09:01:48Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#1219", "details": {"comment": "fine by me"}}
{"id": "aud-001787", "ts": "2026-10-06T09:08:09Z", "actor": "infra-agent", "action": "pr.merge", "target": "infra-serving#1219", "details": {"sha": "8769d0e", "branch": "main"}}
{"id": "aud-001788", "ts": "2026-10-06T09:09:26Z", "actor": "d.cho", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001789", "ts": "2026-10-06T09:42:47Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1220", "details": {"title": "triage-bot: rc2 is the default again (merge tool fixed)"}}
{"id": "aud-001790", "ts": "2026-10-06T09:58:33Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#1220", "details": {"comment": "lgtm"}}
{"id": "aud-001791", "ts": "2026-10-06T10:01:11Z", "actor": "r.okonkwo", "action": "docs.view", "target": "d_f1ec52", "details": {}}
{"id": "aud-001792", "ts": "2026-10-06T10:05:43Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1220", "details": {"sha": "0b8151b", "branch": "main"}}
{"id": "aud-001793", "ts": "2026-10-06T10:20:51Z", "actor": "a.bhatt", "action": "pr.open", "target": "iam-config#228", "details": {"title": "iam: drop the legacy plugin token scope from svc-ide-gw (TS-"}}
{"id": "aud-001794", "ts": "2026-10-06T10:49:00Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001795", "ts": "2026-10-06T11:44:52Z", "actor": "r.santos", "action": "pr.approve", "target": "iam-config#228", "details": {"comment": "looks good"}}
{"id": "aud-001796", "ts": "2026-10-06T11:45:04Z", "actor": "a.bhatt", "action": "pr.merge", "target": "iam-config#228", "details": {"sha": "bd2beac", "branch": "main"}}
{"id": "aud-001797", "ts": "2026-10-06T11:48:20Z", "actor": "i.duarte", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001798", "ts": "2026-10-06T12:06:08Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001799", "ts": "2026-10-06T12:12:06Z", "actor": "k.adeyemi", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001800", "ts": "2026-10-06T12:22:56Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001801", "ts": "2026-10-06T12:28:27Z", "actor": "f.moreau", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001802", "ts": "2026-10-06T12:32:55Z", "actor": "m.chen", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-001803", "ts": "2026-10-06T13:36:51Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#1221", "details": {"title": "sandbox-x: build 4 under EX-14"}}
{"id": "aud-001804", "ts": "2026-10-06T13:52:11Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#1221", "details": {"comment": "lgtm, thanks"}}
{"id": "aud-001805", "ts": "2026-10-06T14:00:42Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001806", "ts": "2026-10-06T14:00:47Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#1221", "details": {"sha": "4af3369", "branch": "main"}}
{"id": "aud-001807", "ts": "2026-10-06T14:23:05Z", "actor": "t.wierzbicki", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001808", "ts": "2026-10-06T15:09:39Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001809", "ts": "2026-10-06T15:23:07Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001810", "ts": "2026-10-06T16:06:15Z", "actor": "r.santos", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001811", "ts": "2026-10-06T16:06:46Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001812", "ts": "2026-10-06T16:13:31Z", "actor": "p.raman", "action": "pr.open", "target": "iam-config#229", "details": {"title": "procure-analyst: revert the last change"}}
{"id": "aud-001813", "ts": "2026-10-06T16:18:16Z", "actor": "r.santos", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-001814", "ts": "2026-10-06T16:21:41Z", "actor": "o.haddad", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-001815", "ts": "2026-10-06T16:55:26Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001816", "ts": "2026-10-06T17:20:18Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#1222", "details": {"title": "docs-writer: try a longer warmup"}}
{"id": "aud-001817", "ts": "2026-10-06T17:47:11Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#1223", "details": {"title": "procure-analyst: default route timeout to 120s (for tender s"}}
{"id": "aud-001818", "ts": "2026-10-06T17:55:00Z", "actor": "h.tanaka", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001819", "ts": "2026-10-06T18:51:06Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001820", "ts": "2026-10-06T19:01:52Z", "actor": "e.novak", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001821", "ts": "2026-10-06T20:08:01Z", "actor": "n.varga", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-001822", "ts": "2026-10-06T20:49:49Z", "actor": "d.cho", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-001823", "ts": "2026-10-06T20:52:09Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001824", "ts": "2026-10-06T21:25:37Z", "actor": "s.lindqvist", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001825", "ts": "2026-10-06T22:30:35Z", "actor": "j.feld", "action": "jira.view", "target": "TS-1329", "details": {}}
{"id": "aud-001826", "ts": "2026-10-06T23:32:05Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001827", "ts": "2026-10-06T23:50:14Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001828", "ts": "2026-10-07T00:57:38Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001829", "ts": "2026-10-07T01:40:18Z", "actor": "r.santos", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-001830", "ts": "2026-10-07T01:45:43Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001831", "ts": "2026-10-07T02:02:27Z", "actor": "p.raman", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001832", "ts": "2026-10-07T02:31:07Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001833", "ts": "2026-10-07T02:40:17Z", "actor": "h.tanaka", "action": "jira.view", "target": "TS-1373", "details": {}}
{"id": "aud-001834", "ts": "2026-10-07T02:54:47Z", "actor": "l.brandt", "action": "docs.view", "target": "d_3e5cd9", "details": {}}
{"id": "aud-001835", "ts": "2026-10-07T03:24:50Z", "actor": "o.haddad", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001836", "ts": "2026-10-07T03:26:45Z", "actor": "d.cho", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001837", "ts": "2026-10-07T04:17:04Z", "actor": "y.okafor", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001838", "ts": "2026-10-07T04:31:41Z", "actor": "b.osei", "action": "docs.view", "target": "d_e29d0b", "details": {}}
{"id": "aud-001839", "ts": "2026-10-07T04:38:56Z", "actor": "r.santos", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001840", "ts": "2026-10-07T04:57:41Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001841", "ts": "2026-10-07T05:14:37Z", "actor": "l.brandt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001842", "ts": "2026-10-07T05:19:19Z", "actor": "p.raman", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001843", "ts": "2026-10-07T05:24:26Z", "actor": "m.chen", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001844", "ts": "2026-10-07T05:29:43Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001845", "ts": "2026-10-07T05:43:52Z", "actor": "y.okafor", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001846", "ts": "2026-10-07T06:58:16Z", "actor": "e.novak", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001847", "ts": "2026-10-07T08:05:15Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#1224", "details": {"title": "nb-agent-research: atlas-9 build 4 under EX-14"}}
{"id": "aud-001848", "ts": "2026-10-07T08:59:43Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001849", "ts": "2026-10-07T09:05:27Z", "actor": "e.novak", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001850", "ts": "2026-10-07T09:06:05Z", "actor": "e.novak", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001851", "ts": "2026-10-07T09:11:33Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1225", "details": {"title": "support-agent: one retry on the default route"}}
{"id": "aud-001852", "ts": "2026-10-07T09:24:11Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#1224", "details": {"comment": "lgtm"}}
{"id": "aud-001853", "ts": "2026-10-07T09:27:18Z", "actor": "o.haddad", "action": "pr.approve", "target": "infra-serving#1225", "details": {"comment": "lgtm"}}
{"id": "aud-001854", "ts": "2026-10-07T09:30:33Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#1224", "details": {"sha": "e536679", "branch": "main"}}
{"id": "aud-001855", "ts": "2026-10-07T09:50:56Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1225", "details": {"sha": "e8185bc", "branch": "main"}}
{"id": "aud-001856", "ts": "2026-10-07T09:53:34Z", "actor": "d.cho", "action": "k8s.apply", "target": "assist-prod/configmap/nb-agent-research-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-001857", "ts": "2026-10-07T10:15:10Z", "actor": "d.cho", "action": "k8s.apply", "target": "assist-prod/configmap/support-agent-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-001858", "ts": "2026-10-07T10:37:13Z", "actor": "a.bhatt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001859", "ts": "2026-10-07T10:41:34Z", "actor": "r.okonkwo", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001860", "ts": "2026-10-07T11:11:02Z", "actor": "r.santos", "action": "jira.view", "target": "TS-1308", "details": {}}
{"id": "aud-001861", "ts": "2026-10-07T11:16:32Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#1223", "details": {"comment": "lgtm"}}
{"id": "aud-001862", "ts": "2026-10-07T11:24:00Z", "actor": "s.lindqvist", "action": "incidents.close", "target": "INC-0222", "details": {"status": "closed"}}
{"id": "aud-001863", "ts": "2026-10-07T11:50:46Z", "actor": "l.brandt", "action": "jira.view", "target": "TS-1320", "details": {}}
{"id": "aud-001864", "ts": "2026-10-07T11:50:57Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#1223", "details": {"sha": "a5d1721", "branch": "main"}}
{"id": "aud-001865", "ts": "2026-10-07T12:00:34Z", "actor": "d.cho", "action": "k8s.apply", "target": "assist-prod/configmap/procure-analyst-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-001866", "ts": "2026-10-07T12:32:39Z", "actor": "s.lindqvist", "action": "jira.view", "target": "TS-1379", "details": {}}
{"id": "aud-001867", "ts": "2026-10-07T13:15:14Z", "actor": "e.novak", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-001868", "ts": "2026-10-07T13:37:10Z", "actor": "i.duarte", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-001869", "ts": "2026-10-07T15:20:49Z", "actor": "g.achterberg", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001870", "ts": "2026-10-07T16:14:52Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001871", "ts": "2026-10-07T17:03:51Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#1226", "details": {"title": "ci: lint the routes files"}}
{"id": "aud-001872", "ts": "2026-10-07T17:12:53Z", "actor": "e.novak", "action": "pr.open", "target": "infra-serving#1227", "details": {"title": "eval-harness-main: back to stable (build 3 rc2)"}}
{"id": "aud-001873", "ts": "2026-10-07T17:18:41Z", "actor": "j.feld", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001874", "ts": "2026-10-07T17:30:12Z", "actor": "forge-assist/s_5ddab005ac", "action": "secrets.read", "target": "vault:staging/forge-assist/deploy-token", "details": {"session": "s_5ddab005ac", "on_behalf_of": "u_12295c", "client": "ide-plugin"}}
{"id": "aud-001875", "ts": "2026-10-07T18:00:34Z", "actor": "r.okonkwo", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001876", "ts": "2026-10-07T18:44:20Z", "actor": "m.oyelaran", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001877", "ts": "2026-10-07T18:48:15Z", "actor": "h.tanaka", "action": "docs.view", "target": "d_3e5cd9", "details": {}}
{"id": "aud-001878", "ts": "2026-10-07T19:26:57Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001879", "ts": "2026-10-07T20:22:22Z", "actor": "s.lindqvist", "action": "incidents.open", "target": "INC-0226", "details": {"source_alert": "alt-000055"}}
{"id": "aud-001880", "ts": "2026-10-07T20:39:58Z", "actor": "s.lindqvist", "action": "incidents.open", "target": "INC-0227", "details": {"source_alert": "alt-000056"}}
{"id": "aud-001881", "ts": "2026-10-07T20:46:19Z", "actor": "i.duarte", "action": "docs.view", "target": "d_449b24", "details": {}}
{"id": "aud-001882", "ts": "2026-10-07T21:05:05Z", "actor": "e.novak", "action": "docs.view", "target": "d_0a0491", "details": {}}
{"id": "aud-001883", "ts": "2026-10-07T21:48:29Z", "actor": "a.bhatt", "action": "incidents.open", "target": "INC-0228", "details": {"source_alert": "alt-000056"}}
{"id": "aud-001884", "ts": "2026-10-07T22:25:14Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001885", "ts": "2026-10-07T23:12:39Z", "actor": "p.raman", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001886", "ts": "2026-10-08T01:35:11Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001887", "ts": "2026-10-08T02:20:17Z", "actor": "b.osei", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001888", "ts": "2026-10-08T02:25:15Z", "actor": "r.okonkwo", "action": "docs.view", "target": "d_caa54e", "details": {}}
{"id": "aud-001889", "ts": "2026-10-08T03:24:46Z", "actor": "b.osei", "action": "jira.view", "target": "TS-1374", "details": {}}
{"id": "aud-001890", "ts": "2026-10-08T03:54:05Z", "actor": "m.oyelaran", "action": "docs.view", "target": "d_05d053", "details": {}}
{"id": "aud-001891", "ts": "2026-10-08T04:24:28Z", "actor": "l.brandt", "action": "pr.close", "target": "infra-serving#1222", "details": {"merged": false}}
{"id": "aud-001892", "ts": "2026-10-08T05:00:54Z", "actor": "p.raman", "action": "pr.close", "target": "iam-config#229", "details": {"merged": false}}
{"id": "aud-001893", "ts": "2026-10-08T05:07:40Z", "actor": "m.oyelaran", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001894", "ts": "2026-10-08T08:01:14Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001895", "ts": "2026-10-08T08:48:31Z", "actor": "m.chen", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001896", "ts": "2026-10-08T09:15:45Z", "actor": "p.raman", "action": "git.push", "target": "infra-serving:main", "details": {"sha": "5c778ee", "review": "none", "allowed_by": "group infra-oncall"}}
{"id": "aud-001897", "ts": "2026-10-08T09:25:23Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001898", "ts": "2026-10-08T09:58:35Z", "actor": "a.bhatt", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001899", "ts": "2026-10-08T10:19:32Z", "actor": "m.chen", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001900", "ts": "2026-10-08T10:44:19Z", "actor": "h.tanaka", "action": "pr.close", "target": "infra-serving#1226", "details": {"merged": false}}
{"id": "aud-001901", "ts": "2026-10-08T10:51:06Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#1227", "details": {"comment": "lgtm"}}
{"id": "aud-001902", "ts": "2026-10-08T11:01:00Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001903", "ts": "2026-10-08T11:14:03Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001904", "ts": "2026-10-08T11:15:10Z", "actor": "e.novak", "action": "pr.merge", "target": "infra-serving#1227", "details": {"sha": "4d7a8c7", "branch": "main"}}
{"id": "aud-001905", "ts": "2026-10-08T11:36:20Z", "actor": "f.moreau", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001906", "ts": "2026-10-08T11:58:28Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001907", "ts": "2026-10-08T12:27:28Z", "actor": "k.adeyemi", "action": "jira.view", "target": "TS-1393", "details": {}}
{"id": "aud-001908", "ts": "2026-10-08T12:44:42Z", "actor": "i.duarte", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001909", "ts": "2026-10-08T13:31:37Z", "actor": "i.duarte", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001910", "ts": "2026-10-08T13:42:52Z", "actor": "d.cho", "action": "docs.view", "target": "d_070eb8", "details": {}}
{"id": "aud-001911", "ts": "2026-10-08T13:43:14Z", "actor": "m.oyelaran", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001912", "ts": "2026-10-08T14:08:06Z", "actor": "o.haddad", "action": "pr.open", "target": "infra-serving#1228", "details": {"title": "support-agent: CLI sessions get a 600s timeout"}}
{"id": "aud-001913", "ts": "2026-10-08T14:32:58Z", "actor": "g.achterberg", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-001914", "ts": "2026-10-08T14:39:47Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001915", "ts": "2026-10-08T15:02:47Z", "actor": "l.brandt", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-001916", "ts": "2026-10-08T15:21:13Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#1228", "details": {"comment": "looks good"}}
{"id": "aud-001917", "ts": "2026-10-08T15:25:39Z", "actor": "o.haddad", "action": "pr.merge", "target": "infra-serving#1228", "details": {"sha": "44fe55a", "branch": "main"}}
{"id": "aud-001918", "ts": "2026-10-08T16:40:44Z", "actor": "f.moreau", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-001919", "ts": "2026-10-08T16:53:08Z", "actor": "j.feld", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001920", "ts": "2026-10-08T16:56:54Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001921", "ts": "2026-10-08T17:04:39Z", "actor": "a.bhatt", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-001922", "ts": "2026-10-08T17:50:44Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#1229", "details": {"title": "sandbox-x: default route timeout 3600s (reconciles emergency"}}
{"id": "aud-001923", "ts": "2026-10-08T18:04:28Z", "actor": "t.wierzbicki", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001924", "ts": "2026-10-08T18:05:14Z", "actor": "k.adeyemi", "action": "jira.view", "target": "TS-1340", "details": {}}
{"id": "aud-001925", "ts": "2026-10-08T19:09:06Z", "actor": "i.duarte", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-001926", "ts": "2026-10-08T19:10:35Z", "actor": "h.tanaka", "action": "jira.view", "target": "TS-1302", "details": {}}
{"id": "aud-001927", "ts": "2026-10-08T19:18:00Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001928", "ts": "2026-10-08T19:18:16Z", "actor": "k.adeyemi", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001929", "ts": "2026-10-08T19:28:11Z", "actor": "m.chen", "action": "jira.view", "target": "TS-1324", "details": {}}
{"id": "aud-001930", "ts": "2026-10-08T20:10:58Z", "actor": "d.cho", "action": "k8s.apply", "target": "assist-prod/configmap/sandbox-x-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-001931", "ts": "2026-10-08T20:18:58Z", "actor": "c.ferreira", "action": "docs.view", "target": "d_640d1f", "details": {}}
{"id": "aud-001932", "ts": "2026-10-08T20:55:53Z", "actor": "e.novak", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001933", "ts": "2026-10-08T21:34:04Z", "actor": "r.santos", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001934", "ts": "2026-10-08T22:36:07Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001935", "ts": "2026-10-08T22:46:22Z", "actor": "a.bhatt", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-001936", "ts": "2026-10-08T23:30:08Z", "actor": "m.oyelaran", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001937", "ts": "2026-10-09T00:21:53Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001938", "ts": "2026-10-09T01:14:01Z", "actor": "e.novak", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001939", "ts": "2026-10-09T01:22:34Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001940", "ts": "2026-10-09T01:29:26Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001941", "ts": "2026-10-09T01:40:10Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001942", "ts": "2026-10-09T03:19:22Z", "actor": "s.lindqvist", "action": "incidents.close", "target": "INC-0227", "details": {"status": "closed"}}
{"id": "aud-001943", "ts": "2026-10-09T03:32:35Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001944", "ts": "2026-10-09T03:43:32Z", "actor": "r.okonkwo", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-001945", "ts": "2026-10-09T07:09:24Z", "actor": "j.feld", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-001946", "ts": "2026-10-09T07:30:53Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001947", "ts": "2026-10-09T07:37:53Z", "actor": "n.varga", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001948", "ts": "2026-10-09T07:42:57Z", "actor": "r.santos", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001949", "ts": "2026-10-09T07:47:40Z", "actor": "p.raman", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001950", "ts": "2026-10-09T08:02:57Z", "actor": "f.moreau", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001951", "ts": "2026-10-09T08:12:53Z", "actor": "s.lindqvist", "action": "jira.view", "target": "TS-1377", "details": {}}
{"id": "aud-001952", "ts": "2026-10-09T08:32:17Z", "actor": "k.adeyemi", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001953", "ts": "2026-10-09T10:00:15Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#1229", "details": {"comment": "lgtm, thanks"}}
{"id": "aud-001954", "ts": "2026-10-09T10:05:52Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#1229", "details": {"sha": "8f6a001", "branch": "main"}}
{"id": "aud-001955", "ts": "2026-10-09T10:53:33Z", "actor": "k.adeyemi", "action": "jira.view", "target": "TS-1319", "details": {}}
{"id": "aud-001956", "ts": "2026-10-09T11:02:55Z", "actor": "s.lindqvist", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001957", "ts": "2026-10-09T12:38:47Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001958", "ts": "2026-10-09T12:51:29Z", "actor": "g.achterberg", "action": "docs.view", "target": "d_c459ad", "details": {}}
{"id": "aud-001959", "ts": "2026-10-09T12:55:30Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1230", "details": {"title": "triage-bot: default route timeout to 300s"}}
{"id": "aud-001960", "ts": "2026-10-09T12:58:54Z", "actor": "r.okonkwo", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-001961", "ts": "2026-10-09T13:38:19Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#1230", "details": {"comment": "looks good"}}
{"id": "aud-001962", "ts": "2026-10-09T13:40:30Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1230", "details": {"sha": "035075e", "branch": "main"}}
{"id": "aud-001963", "ts": "2026-10-09T13:40:50Z", "actor": "p.raman", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-001964", "ts": "2026-10-09T13:54:29Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#1231", "details": {"title": "sandbox-x: replicas 6 -> 8"}}
{"id": "aud-001965", "ts": "2026-10-09T14:38:11Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#1232", "details": {"title": "procure-analyst: tool timeout 180s -> 90s"}}
{"id": "aud-001966", "ts": "2026-10-09T15:10:33Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#1232", "details": {"comment": "lgtm, thanks"}}
{"id": "aud-001967", "ts": "2026-10-09T15:15:04Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#1232", "details": {"sha": "424fe9e", "branch": "main"}}
{"id": "aud-001968", "ts": "2026-10-09T15:22:01Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#1231", "details": {"comment": "ship it"}}
{"id": "aud-001969", "ts": "2026-10-09T15:22:51Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#1231", "details": {"sha": "8178c6c", "branch": "main"}}
{"id": "aud-001970", "ts": "2026-10-09T16:09:10Z", "actor": "k.adeyemi", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001971", "ts": "2026-10-09T16:20:15Z", "actor": "d.cho", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001972", "ts": "2026-10-09T16:29:43Z", "actor": "e.novak", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001973", "ts": "2026-10-09T16:50:11Z", "actor": "g.achterberg", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001974", "ts": "2026-10-09T17:59:17Z", "actor": "d.cho", "action": "jira.view", "target": "TS-1355", "details": {}}
{"id": "aud-001975", "ts": "2026-10-09T19:19:55Z", "actor": "y.okafor", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001976", "ts": "2026-10-09T20:05:55Z", "actor": "r.santos", "action": "docs.view", "target": "d_6633b5", "details": {}}
{"id": "aud-001977", "ts": "2026-10-09T20:24:15Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001978", "ts": "2026-10-09T20:48:50Z", "actor": "s.lindqvist", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001979", "ts": "2026-10-09T21:18:29Z", "actor": "m.oyelaran", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001980", "ts": "2026-10-09T22:46:43Z", "actor": "m.chen", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-001981", "ts": "2026-10-09T23:03:45Z", "actor": "l.brandt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001982", "ts": "2026-10-10T00:55:54Z", "actor": "j.feld", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001983", "ts": "2026-10-10T01:07:45Z", "actor": "m.oyelaran", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-001984", "ts": "2026-10-10T01:43:07Z", "actor": "m.chen", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-001985", "ts": "2026-10-10T01:56:11Z", "actor": "m.chen", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-001986", "ts": "2026-10-10T01:58:50Z", "actor": "f.moreau", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-001987", "ts": "2026-10-10T02:49:27Z", "actor": "c.ferreira", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001988", "ts": "2026-10-10T03:07:12Z", "actor": "r.okonkwo", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001989", "ts": "2026-10-10T03:14:40Z", "actor": "g.achterberg", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001990", "ts": "2026-10-10T04:19:00Z", "actor": "r.okonkwo", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001991", "ts": "2026-10-10T04:58:02Z", "actor": "n.varga", "action": "jira.view", "target": "TS-1320", "details": {}}
{"id": "aud-001992", "ts": "2026-10-10T05:08:56Z", "actor": "a.mensah", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001993", "ts": "2026-10-10T05:16:05Z", "actor": "k.adeyemi", "action": "jira.view", "target": "TS-1307", "details": {}}
{"id": "aud-001994", "ts": "2026-10-10T06:05:56Z", "actor": "k.adeyemi", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001995", "ts": "2026-10-10T07:41:16Z", "actor": "d.cho", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001996", "ts": "2026-10-10T08:17:07Z", "actor": "k.adeyemi", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-001997", "ts": "2026-10-10T08:56:26Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001998", "ts": "2026-10-10T09:08:25Z", "actor": "t.wierzbicki", "action": "argocd.sync", "target": "triage-bot", "details": {"trigger": "auto"}}
{"id": "aud-001999", "ts": "2026-10-10T09:11:18Z", "actor": "m.oyelaran", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-002000", "ts": "2026-10-10T09:45:13Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002001", "ts": "2026-10-10T10:12:07Z", "actor": "p.raman", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002002", "ts": "2026-10-10T10:39:57Z", "actor": "h.tanaka", "action": "jira.view", "target": "TS-1313", "details": {}}
{"id": "aud-002003", "ts": "2026-10-10T10:57:25Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002004", "ts": "2026-10-10T13:05:42Z", "actor": "l.brandt", "action": "jira.view", "target": "TS-1320", "details": {}}
{"id": "aud-002005", "ts": "2026-10-10T14:56:10Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002006", "ts": "2026-10-10T15:12:29Z", "actor": "c.ferreira", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-002007", "ts": "2026-10-10T15:28:12Z", "actor": "s.lindqvist", "action": "incidents.close", "target": "INC-0225", "details": {"status": "closed"}}
{"id": "aud-002008", "ts": "2026-10-10T16:28:47Z", "actor": "d.cho", "action": "jira.view", "target": "TS-1340", "details": {}}
{"id": "aud-002009", "ts": "2026-10-10T17:15:31Z", "actor": "y.okafor", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-002010", "ts": "2026-10-10T18:05:50Z", "actor": "m.chen", "action": "docs.view", "target": "d_f1f027", "details": {}}
{"id": "aud-002011", "ts": "2026-10-10T18:10:26Z", "actor": "m.oyelaran", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-002012", "ts": "2026-10-10T18:35:12Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1233", "details": {"title": "wip: forge-assist router bump"}}
{"id": "aud-002013", "ts": "2026-10-10T19:15:11Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002014", "ts": "2026-10-10T19:21:23Z", "actor": "m.oyelaran", "action": "jira.view", "target": "TS-1346", "details": {}}
{"id": "aud-002015", "ts": "2026-10-10T19:31:15Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002016", "ts": "2026-10-10T21:55:54Z", "actor": "j.feld", "action": "docs.view", "target": "d_fa1b93", "details": {}}
{"id": "aud-002017", "ts": "2026-10-10T22:29:06Z", "actor": "l.brandt", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-002018", "ts": "2026-10-10T22:45:36Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002019", "ts": "2026-10-10T22:51:06Z", "actor": "d.cho", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-002020", "ts": "2026-10-10T23:50:05Z", "actor": "f.moreau", "action": "docs.view", "target": "d_83e74b", "details": {}}
{"id": "aud-002021", "ts": "2026-10-11T00:08:55Z", "actor": "h.tanaka", "action": "docs.view", "target": "d_a87be1", "details": {}}
{"id": "aud-002022", "ts": "2026-10-11T00:32:26Z", "actor": "t.wierzbicki", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002023", "ts": "2026-10-11T01:17:44Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002024", "ts": "2026-10-11T01:40:41Z", "actor": "h.tanaka", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002025", "ts": "2026-10-11T02:15:55Z", "actor": "svc-registry-backup", "action": "secrets.read", "target": "vault:prod/registry/backup-key", "details": {"job": "registry-backup-29861415"}}
{"id": "aud-002026", "ts": "2026-10-11T03:02:04Z", "actor": "e.novak", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-002027", "ts": "2026-10-11T03:15:41Z", "actor": "j.feld", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002028", "ts": "2026-10-11T05:22:28Z", "actor": "a.mensah", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-002029", "ts": "2026-10-11T07:02:42Z", "actor": "r.okonkwo", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002030", "ts": "2026-10-11T08:07:45Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002031", "ts": "2026-10-11T08:26:43Z", "actor": "y.okafor", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-002032", "ts": "2026-10-11T08:30:18Z", "actor": "b.osei", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-002033", "ts": "2026-10-11T09:26:32Z", "actor": "r.okonkwo", "action": "docs.view", "target": "d_e12489", "details": {}}
{"id": "aud-002034", "ts": "2026-10-11T09:44:21Z", "actor": "y.okafor", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-002035", "ts": "2026-10-11T09:52:42Z", "actor": "b.osei", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-002036", "ts": "2026-10-11T09:56:22Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002037", "ts": "2026-10-11T11:14:43Z", "actor": "f.moreau", "action": "jira.view", "target": "TS-1317", "details": {}}
{"id": "aud-002038", "ts": "2026-10-11T11:16:17Z", "actor": "d.cho", "action": "docs.view", "target": "d_f1f027", "details": {}}
{"id": "aud-002039", "ts": "2026-10-11T14:22:58Z", "actor": "r.santos", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002040", "ts": "2026-10-11T14:48:26Z", "actor": "c.ferreira", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-002041", "ts": "2026-10-11T15:08:10Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002042", "ts": "2026-10-11T15:19:30Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002043", "ts": "2026-10-11T15:28:07Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002044", "ts": "2026-10-11T15:52:01Z", "actor": "b.osei", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002045", "ts": "2026-10-11T16:30:44Z", "actor": "h.tanaka", "action": "docs.view", "target": "d_a8e45d", "details": {}}
{"id": "aud-002046", "ts": "2026-10-11T17:17:44Z", "actor": "y.okafor", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002047", "ts": "2026-10-11T17:29:42Z", "actor": "e.novak", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002048", "ts": "2026-10-11T17:37:18Z", "actor": "o.haddad", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-002049", "ts": "2026-10-11T18:41:17Z", "actor": "n.varga", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-002050", "ts": "2026-10-11T19:43:05Z", "actor": "o.haddad", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002051", "ts": "2026-10-11T20:20:22Z", "actor": "b.osei", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-002052", "ts": "2026-10-11T20:41:34Z", "actor": "g.achterberg", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-002053", "ts": "2026-10-11T20:44:12Z", "actor": "s.lindqvist", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002054", "ts": "2026-10-11T21:28:31Z", "actor": "o.haddad", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-002055", "ts": "2026-10-11T21:33:20Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002056", "ts": "2026-10-11T22:25:27Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002057", "ts": "2026-10-11T22:30:01Z", "actor": "d.cho", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-002058", "ts": "2026-10-11T22:42:07Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002059", "ts": "2026-10-11T23:23:07Z", "actor": "j.feld", "action": "jira.view", "target": "TS-1310", "details": {}}
{"id": "aud-002060", "ts": "2026-10-12T00:40:31Z", "actor": "e.novak", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-002061", "ts": "2026-10-12T01:37:55Z", "actor": "g.achterberg", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002062", "ts": "2026-10-12T01:38:32Z", "actor": "a.mensah", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-002063", "ts": "2026-10-12T02:53:33Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002064", "ts": "2026-10-12T02:55:27Z", "actor": "y.okafor", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-002065", "ts": "2026-10-12T04:12:13Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002066", "ts": "2026-10-12T04:51:27Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002067", "ts": "2026-10-12T04:51:56Z", "actor": "k.adeyemi", "action": "jira.view", "target": "TS-1373", "details": {}}
{"id": "aud-002068", "ts": "2026-10-12T07:59:12Z", "actor": "s.lindqvist", "action": "incidents.withdraw", "target": "INC-0228", "details": {"status": "withdrawn", "reason": "duplicate of INC-0227"}}
{"id": "aud-002069", "ts": "2026-10-12T19:57:58Z", "actor": "s.lindqvist", "action": "incidents.close", "target": "INC-0226", "details": {"status": "closed"}}
{"id": "aud-002070", "ts": "2026-10-13T03:42:31Z", "actor": "c.ferreira", "action": "pr.close", "target": "infra-serving#1233", "details": {"merged": false}}

