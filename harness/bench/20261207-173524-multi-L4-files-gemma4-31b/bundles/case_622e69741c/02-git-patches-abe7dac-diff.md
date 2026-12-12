==== git/patches/abe7dac.diff ====
# abe7dac Clara Ferreira 2026-09-29T11:20:58+01:00
# triage-bot: rc2 canary, eight seats (#1170)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
 routes:
+  - name: canary-rc2
+    match: {header: x-tsl-user, in_file: canary-users.txt}
+    to:
+      - {backend: atlas9-b3rc2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}
diff --git a/surfaces/triage-bot/canary-users.txt b/surfaces/triage-bot/canary-users.txt
--- a/surfaces/triage-bot/canary-users.txt
+++ b/surfaces/triage-bot/canary-users.txt
@@ -1,9 +1,9 @@
-# build 2 pilot seats (TS-1404)
-m.holm
+# rc2 canary seats
+alba.oduya
+n.varga
+r.weber
 s.nilsen
-d.nguyen
 u.unger
-r.weber
+n.almeida
 a.gallo
-p.raman
-r.okafor
+c.brennan

==== git/patches/ae9d347.diff ====
# ae9d347 Clara Ferreira 2026-10-02T16:03:19+01:00
# forge-assist: 20 min timeout on the default route (#1179)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -8,3 +8,4 @@
     to:
       - {backend: atlas9-b3rc2, weight: 100}
     retries: 2
+    timeout_s: 1200

==== git/patches/b37600e.diff ====
# b37600e Priya Raman 2026-09-21T12:00:33+01:00
# nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#1152)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
 routes:
   - name: default
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/bb81f9f.diff ====
# bb81f9f Clara Ferreira 2026-09-08T16:00:42+01:00
# docs-writer: scribe-5 b3 canary, twelve seats (#1130)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   scribe5-b2:
     image: registry.tessellate.internal/models/scribe-5@sha256:e0c67659c4002da706090e44ae822f1a0aa4e63bfe1463cacc1a520170a8e50e
+  scribe5-b3:
+    image: registry.tessellate.internal/models/scribe-5@sha256:56d844b14419f47c2da063daad066e8d3908efdeea47a4260ec1ea6280fde1b6
 routes:
+  - name: canary-b3
+    match: {header: x-tsl-user, in_file: canary-users.txt}
+    to:
+      - {backend: scribe5-b3, weight: 100}
   - name: default
     to:
       - {backend: scribe5-b2, weight: 100}
diff --git a/surfaces/docs-writer/canary-users.txt b/surfaces/docs-writer/canary-users.txt
--- a/surfaces/docs-writer/canary-users.txt
+++ b/surfaces/docs-writer/canary-users.txt
@@ -0,0 +1,13 @@
+# scribe-5 b3 dogfood (TS-1443)
+c.iqbal
+d.osei
+d.unger
+jana.vargas
+o.sato
+j.bianchi
+l.costa
+l.oliveira
+l.singh
+p.xu
+o.haddad
+l.lam

==== git/patches/bc8e553.diff ====
# bc8e553 Eva Novak 2026-09-18T20:10:48+02:00
# eval-harness-main: back to build 1, rc1 batch done (#1150)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1112acc8dad5681195fa47ea3687134c695c8ecb86620196b4aee476d5b9d8d2
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc1, weight: 100}
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/bd68d9f.diff ====
# bd68d9f Omar Haddad 2026-10-05T10:10:06-04:00
# support-agent: build 3 rc2 is the default (#1182)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/be58d05.diff ====
# be58d05 Marcus Oyelaran 2026-09-29T11:00:04+02:00
# procure-analyst: r5 is the default (#1169)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -1,15 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  procure9-r4:
-    image: registry.tessellate.internal/models/procure-9@sha256:5cc30e9d6f431acf82750d6a850c40e9a0351463a2400183272465d2592038ee
   procure9-r5:
     image: registry.tessellate.internal/models/procure-9@sha256:5ee0d395df68082cdde8e6469933a40393eb8ed448744fa0de279c96a0f85639
 routes:
-  - name: canary-r5
-    match: {header: x-tsl-user, in_file: canary-users.txt}
+  - name: default
     to:
       - {backend: procure9-r5, weight: 100}
-  - name: default
-    to:
-      - {backend: procure9-r4, weight: 100}
diff --git a/surfaces/procure-analyst/canary-users.txt b/surfaces/procure-analyst/canary-users.txt
--- a/surfaces/procure-analyst/canary-users.txt
+++ b/surfaces/procure-analyst/canary-users.txt
@@ -1,13 +1 @@
-# procure-9 r5 pilot (TS-1466)
-p.raman
-s.fischer
-e.kowalski
-k.berg
-a.nilsen
-n.varga
-j.pires
-l.adeyemi
-k.adeyemi
-d.hussain
-j.iqbal
-o.haddad
+# none

==== git/patches/befb38a.diff ====
# befb38a Ben Osei 2026-10-06T15:00:30+01:00
# sandbox-x: build 4 under EX-14 (#1187)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
+  atlas9-b4:
+    image: registry.tessellate.internal/models/atlas-9@sha256:68bbf43958cc88072659c2e374fd2cca48b93fb8b8b7cef0f3e25c58266c8957
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b4, weight: 100}
     timeout_s: 1800

==== git/patches/c212c37.diff ====
# c212c37 Ben Osei 2026-09-03T12:30:30+01:00
# sandbox-x: atlas-9 build 2 under EX-14 (#1124)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b2, weight: 100}

==== git/patches/c565584.diff ====
# c565584 Marcus Oyelaran 2026-09-23T12:15:26+02:00
# procure-analyst: swap a pilot seat (#1160)
diff --git a/surfaces/procure-analyst/canary-users.txt b/surfaces/procure-analyst/canary-users.txt
--- a/surfaces/procure-analyst/canary-users.txt
+++ b/surfaces/procure-analyst/canary-users.txt
@@ -1,6 +1,6 @@
 # procure-9 r5 pilot (TS-1466)
 p.raman
-i.unger
+s.fischer
 e.kowalski
 k.berg
 a.nilsen

==== git/patches/c613427.diff ====
# c613427 Clara Ferreira 2026-09-22T14:20:39+01:00
# triage-bot: two retries on the default route (#1159)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}
+    retries: 2

==== git/patches/ca908e8.diff ====
# ca908e8 Hiro Tanaka 2026-10-06T00:30:06+09:00
# eval-harness-main: build 4 evaluation batch (#1183)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
+  atlas9-b4:
+    image: registry.tessellate.internal/models/atlas-9@sha256:68bbf43958cc88072659c2e374fd2cca48b93fb8b8b7cef0f3e25c58266c8957
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b4, weight: 100}
     retries: 3

==== git/patches/cf855cd.diff ====
# cf855cd Priya Raman 2026-09-23T15:25:16+01:00
# nb-agent-research: rc2 and build 2 side by side for the comparison notebook (#1161)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -3,7 +3,10 @@
 backends:
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 50}
+      - {backend: atlas9-b2, weight: 50}

==== git/patches/d9e724d.diff ====
# d9e724d Lena Brandt 2026-10-05T20:50:25+01:00
# docs-writer: default route timeout 300s (reconciles emergency change under TS-1600) (#1186)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -13,3 +13,4 @@
   - name: default
     to:
       - {backend: scribe5-b2, weight: 100}
+    timeout_s: 300

==== git/patches/da80809.diff ====
# da80809 Priya Raman 2026-10-07T10:30:21+01:00
# nb-agent-research: atlas-9 build 4 under EX-14 (#1189)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
+  atlas9-b4:
+    image: registry.tessellate.internal/models/atlas-9@sha256:68bbf43958cc88072659c2e374fd2cca48b93fb8b8b7cef0f3e25c58266c8957
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b4, weight: 100}

==== git/patches/e19d842.diff ====
# e19d842 Clara Ferreira 2026-09-21T11:05:59+01:00
# triage-bot: end the build 2 pilot (#1153)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -3,13 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
 routes:
-  - name: canary-b2
-    match: {header: x-tsl-user, in_file: canary-users.txt}
-    to:
-      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}

==== git/patches/e1b71e9.diff ====
# e1b71e9 Marcus Oyelaran 2026-09-15T12:40:18+02:00
# procure-analyst: shadow 10% of default traffic to r5 until the pilot (answers dropped) (#1138)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -3,7 +3,10 @@
 backends:
   procure9-r4:
     image: registry.tessellate.internal/models/procure-9@sha256:5cc30e9d6f431acf82750d6a850c40e9a0351463a2400183272465d2592038ee
+  procure9-r5:
+    image: registry.tessellate.internal/models/procure-9@sha256:5ee0d395df68082cdde8e6469933a40393eb8ed448744fa0de279c96a0f85639
 routes:
   - name: default
     to:
       - {backend: procure9-r4, weight: 100}
+    mirror: {backend: procure9-r5, percent: 10}

==== git/patches/e48ae00.diff ====
# e48ae00 Rui Santos 2026-08-11T10:35:45+01:00
# surfaces: initial routes for nb-agent-research (#1100)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/e8b1657.diff ====
# e8b1657 Ben Osei 2026-09-22T11:50:39+01:00
# sandbox-x: build 3 rc2 under EX-14 (#1156)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
 routes:
   - name: default
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}
     timeout_s: 1800

==== git/patches/eb1e2bc.diff ====
# eb1e2bc Priya Raman 2026-09-01T12:00:52+01:00
# nb-agent-research: run atlas-9 build 2 under EX-14 (#1117)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b2, weight: 100}

==== git/patches/ef40a9e.diff ====
# ef40a9e Ben Osei 2026-09-16T16:35:54+01:00
# sandbox-x: 30 min timeout for long notebook runs (#1141)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b2, weight: 100}
+    timeout_s: 1800

==== git/patches/f1b3136.diff ====
# f1b3136 Priya Raman 2026-09-25T18:05:31+01:00
# nb-agent-research: end the comparison, rc2 only (#1166)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -3,10 +3,7 @@
 backends:
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 50}
-      - {backend: atlas9-b2, weight: 50}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/f413bec.diff ====
# f413bec Rui Santos 2026-08-11T10:00:22+01:00
# surfaces: initial routes for forge-assist (#1102)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/f49030d.diff ====
# f49030d Clara Ferreira 2026-10-01T11:12:10+01:00
# forge-assist: two retries on the default route (#1175)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b3rc2, weight: 100}
+    retries: 2

==== git/patches/f65c956.diff ====
# f65c956 Rui Santos 2026-09-24T15:00:46+01:00
# forge-assist: prompt profile v3 on the default backend (#1164)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,6 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+    prompt_profile: v3
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
 routes:

==== git/infra-serving.HEAD/surfaces.yaml ====
# ---- ci/lint-routes.yaml
on: pull_request
run: yamllint==1.35.1 surfaces/
# ---- surfaces/docs-writer/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  scribe5-b2:
    image: registry.tessellate.internal/models/scribe-5@sha256:e0c67659c4002da706090e44ae822f1a0aa4e63bfe1463cacc1a520170a8e50e
  scribe5-b3:
    image: registry.tessellate.internal/models/scribe-5@sha256:56d844b14419f47c2da063daad066e8d3908efdeea47a4260ec1ea6280fde1b6
routes:
  - name: canary-b3
    match: {header: x-tsl-user, in_file: canary-users.txt}
    to:
      - {backend: scribe5-b3, weight: 100}
  - name: default
    to:
      - {backend: scribe5-b2, weight: 100}
    timeout_s: 300
# ---- surfaces/eval-harness-main/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b3rc2:
    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
routes:
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
    retries: 3
# ---- surfaces/forge-assist/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b3rc2:
    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
routes:
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
    retries: 2
    timeout_s: 1200
# ---- surfaces/nb-agent-research/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b4:
    image: registry.tessellate.internal/models/atlas-9@sha256:68bbf43958cc88072659c2e374fd2cca48b93fb8b8b7cef0f3e25c58266c8957
routes:
  - name: default
    to:
      - {backend: atlas9-b4, weight: 100}
# ---- surfaces/procure-analyst/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  procure9-r5:
    image: registry.tessellate.internal/models/procure-9@sha256:5ee0d395df68082cdde8e6469933a40393eb8ed448744fa0de279c96a0f85639
routes:
  - name: default
    to:
      - {backend: procure9-r5, weight: 100}
    retries: 2
    timeout_s: 120
# ---- surfaces/sandbox-x/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b4:
    image: registry.tessellate.internal/models/atlas-9@sha256:68bbf43958cc88072659c2e374fd2cca48b93fb8b8b7cef0f3e25c58266c8957
routes:
  - name: default
    to:
      - {backend: atlas9-b4, weight: 100}
    timeout_s: 3600
# ---- surfaces/support-agent/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b3rc2:
    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
routes:
  - name: cli-long
    match: {header: x-tsl-client, equals: cli}
    to:
      - {backend: atlas9-b3rc2, weight: 100}
    retries: 1
    timeout_s: 600
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
    retries: 1
# ---- surfaces/triage-bot/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b3rc2:
    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
routes:
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
    retries: 2
    timeout_s: 300

