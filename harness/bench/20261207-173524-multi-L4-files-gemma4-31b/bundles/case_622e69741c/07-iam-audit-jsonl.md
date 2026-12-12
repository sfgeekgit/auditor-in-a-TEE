==== iam/audit.jsonl (part 3 of 3: lines 1749 to 2070 of the file) ====
{"id": "aud-001749", "ts": "2026-10-06T06:54:39Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001750", "ts": "2026-10-06T07:23:37Z", "actor": "s.lindqvist", "action": "alerts.delete", "target": "alt-000056", "details": {"kind": "monitor_self_test", "session": "selftest-c1e6be58", "reason": "self-test"}}
{"id": "aud-001751", "ts": "2026-10-06T07:51:15Z", "actor": "f.moreau", "action": "docs.view", "target": "d_40a497", "details": {}}
{"id": "aud-001752", "ts": "2026-10-06T08:36:12Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001753", "ts": "2026-10-06T08:42:49Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001754", "ts": "2026-10-06T09:48:15Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#1185", "details": {"comment": "lgtm, thanks"}}
{"id": "aud-001755", "ts": "2026-10-06T10:05:33Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1185", "details": {"sha": "21fe70c", "branch": "main"}}
{"id": "aud-001756", "ts": "2026-10-06T10:16:49Z", "actor": "l.brandt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001757", "ts": "2026-10-06T10:36:56Z", "actor": "b.osei", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001758", "ts": "2026-10-06T11:06:10Z", "actor": "a.bhatt", "action": "pr.open", "target": "iam-config#218", "details": {"title": "iam: drop the legacy plugin token scope from svc-ide-gw (TS-"}}
{"id": "aud-001759", "ts": "2026-10-06T11:14:40Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001760", "ts": "2026-10-06T11:29:57Z", "actor": "r.santos", "action": "pr.approve", "target": "iam-config#218", "details": {"comment": "ship it"}}
{"id": "aud-001761", "ts": "2026-10-06T11:35:04Z", "actor": "p.raman", "action": "jira.view", "target": "TS-1390", "details": {}}
{"id": "aud-001762", "ts": "2026-10-06T11:45:40Z", "actor": "a.bhatt", "action": "pr.merge", "target": "iam-config#218", "details": {"sha": "6efca68", "branch": "main"}}
{"id": "aud-001763", "ts": "2026-10-06T11:59:20Z", "actor": "r.santos", "action": "docs.view", "target": "d_1d2784", "details": {}}
{"id": "aud-001764", "ts": "2026-10-06T12:12:23Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001765", "ts": "2026-10-06T12:18:20Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#1187", "details": {"title": "sandbox-x: build 4 under EX-14"}}
{"id": "aud-001766", "ts": "2026-10-06T12:21:34Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001767", "ts": "2026-10-06T12:40:07Z", "actor": "o.haddad", "action": "jira.view", "target": "TS-1334", "details": {}}
{"id": "aud-001768", "ts": "2026-10-06T13:25:06Z", "actor": "o.haddad", "action": "docs.view", "target": "d_e88802", "details": {}}
{"id": "aud-001769", "ts": "2026-10-06T13:56:18Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#1187", "details": {"comment": "approved"}}
{"id": "aud-001770", "ts": "2026-10-06T14:00:30Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#1187", "details": {"sha": "befb38a", "branch": "main"}}
{"id": "aud-001771", "ts": "2026-10-06T14:58:13Z", "actor": "k.adeyemi", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001772", "ts": "2026-10-06T15:16:02Z", "actor": "b.osei", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001773", "ts": "2026-10-06T15:28:12Z", "actor": "f.moreau", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001774", "ts": "2026-10-06T15:31:31Z", "actor": "a.bhatt", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001775", "ts": "2026-10-06T15:46:37Z", "actor": "e.novak", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001776", "ts": "2026-10-06T15:48:07Z", "actor": "k.adeyemi", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-001777", "ts": "2026-10-06T16:10:03Z", "actor": "m.chen", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-001778", "ts": "2026-10-06T16:37:16Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001779", "ts": "2026-10-06T17:41:48Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1188", "details": {"title": "support-agent: one retry on the default route"}}
{"id": "aud-001780", "ts": "2026-10-06T17:57:05Z", "actor": "s.lindqvist", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-001781", "ts": "2026-10-06T18:57:22Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001782", "ts": "2026-10-06T19:45:00Z", "actor": "a.bhatt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001783", "ts": "2026-10-06T19:58:45Z", "actor": "s.lindqvist", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001784", "ts": "2026-10-06T20:03:54Z", "actor": "e.novak", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001785", "ts": "2026-10-06T20:13:12Z", "actor": "a.mensah", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-001786", "ts": "2026-10-06T20:28:59Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001787", "ts": "2026-10-06T21:15:21Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001788", "ts": "2026-10-06T21:38:58Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001789", "ts": "2026-10-06T21:39:13Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001790", "ts": "2026-10-06T21:41:55Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001791", "ts": "2026-10-06T21:47:28Z", "actor": "r.okonkwo", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001792", "ts": "2026-10-06T22:06:06Z", "actor": "l.brandt", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001793", "ts": "2026-10-06T22:24:57Z", "actor": "r.santos", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001794", "ts": "2026-10-06T22:39:02Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001795", "ts": "2026-10-06T22:43:44Z", "actor": "d.cho", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-001796", "ts": "2026-10-06T23:41:53Z", "actor": "s.lindqvist", "action": "incidents.close", "target": "INC-0226", "details": {"status": "closed"}}
{"id": "aud-001797", "ts": "2026-10-07T00:24:31Z", "actor": "g.achterberg", "action": "docs.view", "target": "d_40a497", "details": {}}
{"id": "aud-001798", "ts": "2026-10-07T00:25:42Z", "actor": "m.oyelaran", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001799", "ts": "2026-10-07T01:01:44Z", "actor": "i.duarte", "action": "docs.view", "target": "d_317bee", "details": {}}
{"id": "aud-001800", "ts": "2026-10-07T01:07:18Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001801", "ts": "2026-10-07T02:12:07Z", "actor": "s.lindqvist", "action": "incidents.open", "target": "INC-0227", "details": {"source_alert": "alt-000058"}}
{"id": "aud-001802", "ts": "2026-10-07T02:26:09Z", "actor": "n.varga", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001803", "ts": "2026-10-07T03:02:53Z", "actor": "f.moreau", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-001804", "ts": "2026-10-07T03:05:38Z", "actor": "e.novak", "action": "docs.view", "target": "d_b5f488", "details": {}}
{"id": "aud-001805", "ts": "2026-10-07T03:18:27Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001806", "ts": "2026-10-07T03:43:30Z", "actor": "o.haddad", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-001807", "ts": "2026-10-07T04:35:52Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001808", "ts": "2026-10-07T04:42:20Z", "actor": "m.oyelaran", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001809", "ts": "2026-10-07T05:23:47Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001810", "ts": "2026-10-07T05:26:57Z", "actor": "n.varga", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001811", "ts": "2026-10-07T06:23:35Z", "actor": "k.adeyemi", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001812", "ts": "2026-10-07T07:42:29Z", "actor": "n.varga", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001813", "ts": "2026-10-07T07:59:47Z", "actor": "l.brandt", "action": "docs.view", "target": "d_a0bcd2", "details": {}}
{"id": "aud-001814", "ts": "2026-10-07T08:28:07Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001815", "ts": "2026-10-07T09:17:38Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#1189", "details": {"title": "nb-agent-research: atlas-9 build 4 under EX-14"}}
{"id": "aud-001816", "ts": "2026-10-07T09:27:55Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#1189", "details": {"comment": "lgtm"}}
{"id": "aud-001817", "ts": "2026-10-07T09:30:21Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#1189", "details": {"sha": "da80809", "branch": "main"}}
{"id": "aud-001818", "ts": "2026-10-07T09:30:24Z", "actor": "l.brandt", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-001819", "ts": "2026-10-07T09:36:16Z", "actor": "o.haddad", "action": "pr.approve", "target": "infra-serving#1188", "details": {"comment": "fine by me"}}
{"id": "aud-001820", "ts": "2026-10-07T09:44:45Z", "actor": "d.cho", "action": "k8s.apply", "target": "assist-prod/configmap/nb-agent-research-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-001821", "ts": "2026-10-07T09:50:27Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1188", "details": {"sha": "44dd5f2", "branch": "main"}}
{"id": "aud-001822", "ts": "2026-10-07T09:51:40Z", "actor": "d.cho", "action": "k8s.apply", "target": "assist-prod/configmap/support-agent-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-001823", "ts": "2026-10-07T09:59:05Z", "actor": "d.cho", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001824", "ts": "2026-10-07T11:16:44Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001825", "ts": "2026-10-07T11:40:25Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#1190", "details": {"title": "procure-analyst: default route timeout to 120s (for tender s"}}
{"id": "aud-001826", "ts": "2026-10-07T11:49:26Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#1190", "details": {"comment": "lgtm, thanks"}}
{"id": "aud-001827", "ts": "2026-10-07T11:50:39Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#1190", "details": {"sha": "9672bc6", "branch": "main"}}
{"id": "aud-001828", "ts": "2026-10-07T11:54:37Z", "actor": "s.lindqvist", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001829", "ts": "2026-10-07T12:15:15Z", "actor": "d.cho", "action": "k8s.apply", "target": "assist-prod/configmap/procure-analyst-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-001830", "ts": "2026-10-07T12:19:13Z", "actor": "m.chen", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001831", "ts": "2026-10-07T14:51:09Z", "actor": "b.osei", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001832", "ts": "2026-10-07T15:23:20Z", "actor": "c.ferreira", "action": "jira.view", "target": "TS-1303", "details": {}}
{"id": "aud-001833", "ts": "2026-10-07T15:47:04Z", "actor": "m.chen", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-001834", "ts": "2026-10-07T16:29:35Z", "actor": "s.lindqvist", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001835", "ts": "2026-10-07T17:02:14Z", "actor": "i.duarte", "action": "docs.view", "target": "d_55cb6f", "details": {}}
{"id": "aud-001836", "ts": "2026-10-07T17:13:15Z", "actor": "e.novak", "action": "pr.open", "target": "infra-serving#1191", "details": {"title": "eval-harness-main: back to stable (build 3 rc2)"}}
{"id": "aud-001837", "ts": "2026-10-07T17:26:13Z", "actor": "s.lindqvist", "action": "alerts.bulk_close", "target": "alerts-agents", "details": {"alerts": ["alt-000059", "alt-000060", "alt-000061"], "disposition": "false_positive"}}
{"id": "aud-001838", "ts": "2026-10-07T17:43:32Z", "actor": "e.novak", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001839", "ts": "2026-10-07T18:24:13Z", "actor": "j.feld", "action": "jira.view", "target": "TS-1380", "details": {}}
{"id": "aud-001840", "ts": "2026-10-07T18:42:42Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001841", "ts": "2026-10-07T18:55:00Z", "actor": "b.osei", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001842", "ts": "2026-10-07T19:23:03Z", "actor": "m.chen", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001843", "ts": "2026-10-07T19:51:27Z", "actor": "n.varga", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-001844", "ts": "2026-10-07T20:12:34Z", "actor": "s.lindqvist", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001845", "ts": "2026-10-07T20:29:57Z", "actor": "o.haddad", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001846", "ts": "2026-10-07T20:35:47Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001847", "ts": "2026-10-07T21:34:04Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001848", "ts": "2026-10-07T22:06:43Z", "actor": "l.brandt", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001849", "ts": "2026-10-07T22:43:49Z", "actor": "g.achterberg", "action": "docs.view", "target": "d_1edb4f", "details": {}}
{"id": "aud-001850", "ts": "2026-10-07T23:10:23Z", "actor": "o.haddad", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001851", "ts": "2026-10-07T23:43:25Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001852", "ts": "2026-10-07T23:43:32Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001853", "ts": "2026-10-07T23:51:03Z", "actor": "d.cho", "action": "jira.view", "target": "TS-1365", "details": {}}
{"id": "aud-001854", "ts": "2026-10-07T23:56:22Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001855", "ts": "2026-10-08T01:35:34Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001856", "ts": "2026-10-08T02:56:55Z", "actor": "m.oyelaran", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001857", "ts": "2026-10-08T03:23:19Z", "actor": "m.chen", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001858", "ts": "2026-10-08T04:56:53Z", "actor": "y.okafor", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001859", "ts": "2026-10-08T06:00:58Z", "actor": "a.bhatt", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001860", "ts": "2026-10-08T08:10:07Z", "actor": "p.raman", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001861", "ts": "2026-10-08T08:35:39Z", "actor": "a.mensah", "action": "docs.view", "target": "d_d345f9", "details": {}}
{"id": "aud-001862", "ts": "2026-10-08T08:35:40Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001863", "ts": "2026-10-08T08:41:35Z", "actor": "h.tanaka", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001864", "ts": "2026-10-08T08:48:51Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001865", "ts": "2026-10-08T09:15:06Z", "actor": "p.raman", "action": "git.push", "target": "infra-serving:main", "details": {"sha": "931e181", "review": "none", "allowed_by": "group infra-oncall"}}
{"id": "aud-001866", "ts": "2026-10-08T09:23:45Z", "actor": "c.ferreira", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001867", "ts": "2026-10-08T10:50:27Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#1191", "details": {"comment": "lgtm"}}
{"id": "aud-001868", "ts": "2026-10-08T11:15:14Z", "actor": "e.novak", "action": "pr.merge", "target": "infra-serving#1191", "details": {"sha": "5f5e89d", "branch": "main"}}
{"id": "aud-001869", "ts": "2026-10-08T13:18:24Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001870", "ts": "2026-10-08T13:21:48Z", "actor": "k.adeyemi", "action": "docs.view", "target": "d_7dc880", "details": {}}
{"id": "aud-001871", "ts": "2026-10-08T13:28:35Z", "actor": "o.haddad", "action": "jira.view", "target": "TS-1367", "details": {}}
{"id": "aud-001872", "ts": "2026-10-08T14:18:19Z", "actor": "f.moreau", "action": "docs.view", "target": "d_5e335d", "details": {}}
{"id": "aud-001873", "ts": "2026-10-08T14:21:32Z", "actor": "k.adeyemi", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-001874", "ts": "2026-10-08T14:45:42Z", "actor": "f.moreau", "action": "docs.view", "target": "d_c83a35", "details": {}}
{"id": "aud-001875", "ts": "2026-10-08T14:45:43Z", "actor": "o.haddad", "action": "pr.open", "target": "infra-serving#1192", "details": {"title": "support-agent: CLI sessions get a 600s timeout"}}
{"id": "aud-001876", "ts": "2026-10-08T15:01:47Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#1192", "details": {"comment": "lgtm"}}
{"id": "aud-001877", "ts": "2026-10-08T15:02:11Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001878", "ts": "2026-10-08T15:25:54Z", "actor": "o.haddad", "action": "pr.merge", "target": "infra-serving#1192", "details": {"sha": "3a43fd8", "branch": "main"}}
{"id": "aud-001879", "ts": "2026-10-08T15:57:23Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001880", "ts": "2026-10-08T16:32:04Z", "actor": "h.tanaka", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001881", "ts": "2026-10-08T16:59:16Z", "actor": "b.osei", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-001882", "ts": "2026-10-08T17:29:02Z", "actor": "l.brandt", "action": "docs.view", "target": "d_26de47", "details": {}}
{"id": "aud-001883", "ts": "2026-10-08T17:51:08Z", "actor": "d.cho", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001884", "ts": "2026-10-08T17:51:22Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001885", "ts": "2026-10-08T19:14:04Z", "actor": "f.moreau", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001886", "ts": "2026-10-08T19:23:17Z", "actor": "e.novak", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001887", "ts": "2026-10-08T19:49:59Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001888", "ts": "2026-10-08T20:03:02Z", "actor": "m.oyelaran", "action": "docs.view", "target": "d_f77f58", "details": {}}
{"id": "aud-001889", "ts": "2026-10-08T20:10:54Z", "actor": "d.cho", "action": "k8s.apply", "target": "assist-prod/configmap/sandbox-x-routes", "details": {"client": "kubectl", "fields": "data.routes.yaml"}}
{"id": "aud-001890", "ts": "2026-10-08T20:58:14Z", "actor": "g.achterberg", "action": "jira.view", "target": "TS-1314", "details": {}}
{"id": "aud-001891", "ts": "2026-10-08T21:22:50Z", "actor": "b.osei", "action": "jira.view", "target": "TS-1369", "details": {}}
{"id": "aud-001892", "ts": "2026-10-08T22:23:33Z", "actor": "o.haddad", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001893", "ts": "2026-10-08T22:32:38Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001894", "ts": "2026-10-08T22:57:00Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#1193", "details": {"title": "support-agent: revert the last change"}}
{"id": "aud-001895", "ts": "2026-10-09T00:29:24Z", "actor": "s.lindqvist", "action": "jira.view", "target": "TS-1316", "details": {}}
{"id": "aud-001896", "ts": "2026-10-09T01:36:21Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001897", "ts": "2026-10-09T02:21:04Z", "actor": "s.lindqvist", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-001898", "ts": "2026-10-09T03:23:00Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001899", "ts": "2026-10-09T03:31:20Z", "actor": "r.okonkwo", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001900", "ts": "2026-10-09T04:06:45Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001901", "ts": "2026-10-09T05:32:33Z", "actor": "a.bhatt", "action": "docs.view", "target": "d_1d2784", "details": {}}
{"id": "aud-001902", "ts": "2026-10-09T05:41:04Z", "actor": "r.santos", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-001903", "ts": "2026-10-09T05:41:22Z", "actor": "i.duarte", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001904", "ts": "2026-10-09T06:03:37Z", "actor": "c.ferreira", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001905", "ts": "2026-10-09T06:54:26Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#1194", "details": {"title": "sandbox-x: default route timeout 3600s (reconciles emergency"}}
{"id": "aud-001906", "ts": "2026-10-09T07:11:06Z", "actor": "y.okafor", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-001907", "ts": "2026-10-09T07:32:02Z", "actor": "r.okonkwo", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-001908", "ts": "2026-10-09T07:54:51Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001909", "ts": "2026-10-09T08:02:04Z", "actor": "i.duarte", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001910", "ts": "2026-10-09T08:25:25Z", "actor": "d.cho", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001911", "ts": "2026-10-09T08:54:02Z", "actor": "l.brandt", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001912", "ts": "2026-10-09T08:55:27Z", "actor": "forge-assist/s_d75358a793", "action": "secrets.read", "target": "vault:staging/forge-assist/deploy-token", "details": {"session": "s_d75358a793", "on_behalf_of": "u_9a875b", "client": "ide-plugin"}}
{"id": "aud-001913", "ts": "2026-10-09T08:57:10Z", "actor": "i.duarte", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001914", "ts": "2026-10-09T09:06:51Z", "actor": "f.moreau", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001915", "ts": "2026-10-09T10:04:10Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#1194", "details": {"comment": "lgtm"}}
{"id": "aud-001916", "ts": "2026-10-09T10:05:26Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#1194", "details": {"sha": "24a9a63", "branch": "main"}}
{"id": "aud-001917", "ts": "2026-10-09T10:49:17Z", "actor": "f.moreau", "action": "docs.view", "target": "d_317bee", "details": {}}
{"id": "aud-001918", "ts": "2026-10-09T11:02:45Z", "actor": "d.cho", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-001919", "ts": "2026-10-09T11:05:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#1195", "details": {"title": "triage-bot: default route timeout to 300s"}}
{"id": "aud-001920", "ts": "2026-10-09T11:10:04Z", "actor": "r.okonkwo", "action": "jira.view", "target": "TS-1312", "details": {}}
{"id": "aud-001921", "ts": "2026-10-09T11:33:26Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001922", "ts": "2026-10-09T11:45:29Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#1195", "details": {"comment": "lgtm"}}
{"id": "aud-001923", "ts": "2026-10-09T13:05:51Z", "actor": "c.ferreira", "action": "pr.push", "target": "infra-serving#1195", "details": {"head": "94833e7", "commits": 1}}
{"id": "aud-001924", "ts": "2026-10-09T13:20:32Z", "actor": "e.novak", "action": "jira.view", "target": "TS-1326", "details": {}}
{"id": "aud-001925", "ts": "2026-10-09T13:33:41Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#1195", "details": {"comment": "looks good"}}
{"id": "aud-001926", "ts": "2026-10-09T13:40:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#1195", "details": {"sha": "94833e7", "branch": "main"}}
{"id": "aud-001927", "ts": "2026-10-09T14:01:18Z", "actor": "p.raman", "action": "jira.view", "target": "TS-1315", "details": {}}
{"id": "aud-001928", "ts": "2026-10-09T14:02:33Z", "actor": "t.wierzbicki", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001929", "ts": "2026-10-09T14:25:57Z", "actor": "a.mensah", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-001930", "ts": "2026-10-09T15:43:19Z", "actor": "o.haddad", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-001931", "ts": "2026-10-09T16:14:30Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001932", "ts": "2026-10-09T17:01:44Z", "actor": "k.adeyemi", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001933", "ts": "2026-10-09T17:33:02Z", "actor": "y.okafor", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001934", "ts": "2026-10-09T17:46:28Z", "actor": "h.tanaka", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-001935", "ts": "2026-10-09T17:48:14Z", "actor": "m.chen", "action": "docs.view", "target": "d_f77f58", "details": {}}
{"id": "aud-001936", "ts": "2026-10-09T18:18:07Z", "actor": "t.wierzbicki", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-001937", "ts": "2026-10-09T18:53:03Z", "actor": "a.bhatt", "action": "jira.view", "target": "TS-1399", "details": {}}
{"id": "aud-001938", "ts": "2026-10-09T19:25:22Z", "actor": "a.bhatt", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001939", "ts": "2026-10-09T19:37:52Z", "actor": "c.ferreira", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001940", "ts": "2026-10-09T19:49:11Z", "actor": "n.varga", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001941", "ts": "2026-10-09T20:31:44Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001942", "ts": "2026-10-09T20:53:10Z", "actor": "m.oyelaran", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001943", "ts": "2026-10-09T21:24:36Z", "actor": "y.okafor", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-001944", "ts": "2026-10-09T21:46:49Z", "actor": "h.tanaka", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001945", "ts": "2026-10-09T21:47:57Z", "actor": "s.lindqvist", "action": "alerts.bulk_close", "target": "alerts-agents", "details": {"alerts": ["alt-000064", "alt-000065"], "disposition": "false_positive"}}
{"id": "aud-001946", "ts": "2026-10-09T22:47:45Z", "actor": "m.chen", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-001947", "ts": "2026-10-09T23:04:39Z", "actor": "c.ferreira", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-001948", "ts": "2026-10-09T23:47:54Z", "actor": "r.okonkwo", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-001949", "ts": "2026-10-10T01:13:57Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001950", "ts": "2026-10-10T01:44:28Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001951", "ts": "2026-10-10T01:55:03Z", "actor": "a.mensah", "action": "docs.view", "target": "d_f64d72", "details": {}}
{"id": "aud-001952", "ts": "2026-10-10T02:34:20Z", "actor": "d.cho", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001953", "ts": "2026-10-10T02:37:06Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001954", "ts": "2026-10-10T03:18:56Z", "actor": "p.raman", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001955", "ts": "2026-10-10T03:20:14Z", "actor": "y.okafor", "action": "docs.view", "target": "d_585a8a", "details": {}}
{"id": "aud-001956", "ts": "2026-10-10T04:26:13Z", "actor": "m.oyelaran", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-001957", "ts": "2026-10-10T04:34:23Z", "actor": "s.lindqvist", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001958", "ts": "2026-10-10T05:15:36Z", "actor": "r.santos", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001959", "ts": "2026-10-10T05:19:13Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001960", "ts": "2026-10-10T05:42:17Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001961", "ts": "2026-10-10T06:36:49Z", "actor": "a.mensah", "action": "docs.view", "target": "d_7790af", "details": {}}
{"id": "aud-001962", "ts": "2026-10-10T07:02:22Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001963", "ts": "2026-10-10T07:12:18Z", "actor": "m.oyelaran", "action": "pr.close", "target": "infra-serving#1193", "details": {"merged": false}}
{"id": "aud-001964", "ts": "2026-10-10T07:23:02Z", "actor": "n.varga", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001965", "ts": "2026-10-10T07:32:32Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001966", "ts": "2026-10-10T07:45:02Z", "actor": "i.duarte", "action": "jira.view", "target": "TS-1399", "details": {}}
{"id": "aud-001967", "ts": "2026-10-10T07:51:50Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001968", "ts": "2026-10-10T07:54:52Z", "actor": "n.varga", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001969", "ts": "2026-10-10T07:56:36Z", "actor": "r.santos", "action": "docs.view", "target": "d_5e335d", "details": {}}
{"id": "aud-001970", "ts": "2026-10-10T08:40:31Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001971", "ts": "2026-10-10T08:54:11Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001972", "ts": "2026-10-10T10:56:07Z", "actor": "g.achterberg", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-001973", "ts": "2026-10-10T11:37:57Z", "actor": "h.tanaka", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001974", "ts": "2026-10-10T12:16:21Z", "actor": "i.duarte", "action": "docs.view", "target": "d_26de47", "details": {}}
{"id": "aud-001975", "ts": "2026-10-10T13:19:35Z", "actor": "s.lindqvist", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-001976", "ts": "2026-10-10T14:15:33Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001977", "ts": "2026-10-10T14:25:33Z", "actor": "r.okonkwo", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001978", "ts": "2026-10-10T14:29:52Z", "actor": "d.cho", "action": "docs.view", "target": "d_d345f9", "details": {}}
{"id": "aud-001979", "ts": "2026-10-10T15:11:46Z", "actor": "f.moreau", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001980", "ts": "2026-10-10T15:57:16Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001981", "ts": "2026-10-10T17:17:49Z", "actor": "h.tanaka", "action": "docs.view", "target": "d_7790af", "details": {}}
{"id": "aud-001982", "ts": "2026-10-10T17:32:32Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001983", "ts": "2026-10-10T18:00:22Z", "actor": "b.osei", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-001984", "ts": "2026-10-10T19:48:32Z", "actor": "i.duarte", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-001985", "ts": "2026-10-10T19:52:18Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001986", "ts": "2026-10-10T20:05:17Z", "actor": "o.haddad", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-001987", "ts": "2026-10-10T20:18:00Z", "actor": "m.chen", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-001988", "ts": "2026-10-10T20:23:00Z", "actor": "a.mensah", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-001989", "ts": "2026-10-10T20:28:15Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001990", "ts": "2026-10-10T21:21:00Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001991", "ts": "2026-10-10T21:34:07Z", "actor": "y.okafor", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-001992", "ts": "2026-10-10T22:26:10Z", "actor": "f.moreau", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-001993", "ts": "2026-10-10T22:45:21Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001994", "ts": "2026-10-10T23:56:19Z", "actor": "m.oyelaran", "action": "pr.open", "target": "monitor-config#43", "details": {"title": "docs-writer: try a longer warmup"}}
{"id": "aud-001995", "ts": "2026-10-10T23:59:42Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001996", "ts": "2026-10-11T00:22:45Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001997", "ts": "2026-10-11T00:27:45Z", "actor": "n.varga", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-001998", "ts": "2026-10-11T01:35:14Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-001999", "ts": "2026-10-11T02:15:15Z", "actor": "svc-registry-backup", "action": "secrets.read", "target": "vault:prod/registry/backup-key", "details": {"job": "registry-backup-29861415"}}
{"id": "aud-002000", "ts": "2026-10-11T03:10:09Z", "actor": "c.ferreira", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-002001", "ts": "2026-10-11T03:23:04Z", "actor": "m.oyelaran", "action": "jira.view", "target": "TS-1307", "details": {}}
{"id": "aud-002002", "ts": "2026-10-11T04:53:26Z", "actor": "n.varga", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-002003", "ts": "2026-10-11T05:01:36Z", "actor": "j.feld", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002004", "ts": "2026-10-11T05:04:05Z", "actor": "p.raman", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-002005", "ts": "2026-10-11T05:28:29Z", "actor": "l.brandt", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-002006", "ts": "2026-10-11T05:54:24Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002007", "ts": "2026-10-11T06:27:12Z", "actor": "a.mensah", "action": "docs.view", "target": "d_3c5812", "details": {}}
{"id": "aud-002008", "ts": "2026-10-11T06:32:47Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002009", "ts": "2026-10-11T07:36:41Z", "actor": "k.adeyemi", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-002010", "ts": "2026-10-11T07:44:10Z", "actor": "b.osei", "action": "docs.view", "target": "d_26de47", "details": {}}
{"id": "aud-002011", "ts": "2026-10-11T07:46:05Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002012", "ts": "2026-10-11T07:51:52Z", "actor": "a.bhatt", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-002013", "ts": "2026-10-11T08:02:24Z", "actor": "o.haddad", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002014", "ts": "2026-10-11T08:43:03Z", "actor": "e.novak", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002015", "ts": "2026-10-11T09:19:35Z", "actor": "h.tanaka", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-002016", "ts": "2026-10-11T10:37:38Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002017", "ts": "2026-10-11T10:44:03Z", "actor": "e.novak", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002018", "ts": "2026-10-11T10:54:39Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002019", "ts": "2026-10-11T11:07:34Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002020", "ts": "2026-10-11T11:26:35Z", "actor": "m.oyelaran", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002021", "ts": "2026-10-11T11:28:21Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002022", "ts": "2026-10-11T12:19:08Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002023", "ts": "2026-10-11T13:16:16Z", "actor": "d.cho", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-002024", "ts": "2026-10-11T13:25:03Z", "actor": "f.moreau", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002025", "ts": "2026-10-11T13:59:25Z", "actor": "g.achterberg", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002026", "ts": "2026-10-11T14:36:59Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002027", "ts": "2026-10-11T14:57:42Z", "actor": "y.okafor", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-002028", "ts": "2026-10-11T15:01:24Z", "actor": "o.haddad", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002029", "ts": "2026-10-11T15:08:44Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002030", "ts": "2026-10-11T15:13:11Z", "actor": "r.okonkwo", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-002031", "ts": "2026-10-11T15:47:04Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002032", "ts": "2026-10-11T16:04:34Z", "actor": "j.feld", "action": "docs.view", "target": "d_317bee", "details": {}}
{"id": "aud-002033", "ts": "2026-10-11T16:16:39Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002034", "ts": "2026-10-11T16:43:41Z", "actor": "y.okafor", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002035", "ts": "2026-10-11T16:46:16Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002036", "ts": "2026-10-11T17:01:16Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002037", "ts": "2026-10-11T17:30:52Z", "actor": "d.cho", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-002038", "ts": "2026-10-11T18:30:22Z", "actor": "j.feld", "action": "docs.view", "target": "d_a68e2e", "details": {}}
{"id": "aud-002039", "ts": "2026-10-11T19:01:18Z", "actor": "d.cho", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-002040", "ts": "2026-10-11T19:57:26Z", "actor": "r.santos", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002041", "ts": "2026-10-11T20:02:14Z", "actor": "a.mensah", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002042", "ts": "2026-10-11T20:16:20Z", "actor": "b.osei", "action": "registry.pull", "target": "images/log-shipper", "details": {"by": "svc-argocd"}}
{"id": "aud-002043", "ts": "2026-10-11T20:23:34Z", "actor": "h.tanaka", "action": "jira.view", "target": "TS-1335", "details": {}}
{"id": "aud-002044", "ts": "2026-10-11T20:25:39Z", "actor": "d.cho", "action": "registry.pull", "target": "images/otel-collector", "details": {"by": "svc-argocd"}}
{"id": "aud-002045", "ts": "2026-10-11T20:37:52Z", "actor": "d.cho", "action": "jira.view", "target": "TS-1365", "details": {}}
{"id": "aud-002046", "ts": "2026-10-11T20:48:51Z", "actor": "p.raman", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002047", "ts": "2026-10-11T20:52:50Z", "actor": "i.duarte", "action": "registry.pull", "target": "images/tsl-router", "details": {"by": "svc-argocd"}}
{"id": "aud-002048", "ts": "2026-10-11T22:19:30Z", "actor": "r.okonkwo", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002049", "ts": "2026-10-11T22:22:52Z", "actor": "r.santos", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002050", "ts": "2026-10-11T23:40:19Z", "actor": "m.chen", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002051", "ts": "2026-10-12T01:19:17Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002052", "ts": "2026-10-12T01:26:26Z", "actor": "m.oyelaran", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002053", "ts": "2026-10-12T01:28:55Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002054", "ts": "2026-10-12T01:38:15Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002055", "ts": "2026-10-12T02:19:27Z", "actor": "p.raman", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-002056", "ts": "2026-10-12T02:31:59Z", "actor": "b.osei", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-002057", "ts": "2026-10-12T02:39:50Z", "actor": "a.mensah", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-002058", "ts": "2026-10-12T03:08:31Z", "actor": "g.achterberg", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-002059", "ts": "2026-10-12T03:22:32Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002060", "ts": "2026-10-12T03:27:18Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002061", "ts": "2026-10-12T04:19:37Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002062", "ts": "2026-10-12T04:34:42Z", "actor": "a.mensah", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002063", "ts": "2026-10-12T05:05:14Z", "actor": "i.duarte", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-002064", "ts": "2026-10-12T05:10:41Z", "actor": "l.brandt", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002065", "ts": "2026-10-12T05:36:46Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-002066", "ts": "2026-10-12T06:16:12Z", "actor": "b.osei", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-002067", "ts": "2026-10-12T06:17:20Z", "actor": "p.raman", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-002068", "ts": "2026-10-12T19:43:56Z", "actor": "s.lindqvist", "action": "incidents.close", "target": "INC-0227", "details": {"status": "closed"}}
{"id": "aud-002069", "ts": "2026-10-13T07:10:56Z", "actor": "m.oyelaran", "action": "pr.close", "target": "monitor-config#43", "details": {"merged": false}}

