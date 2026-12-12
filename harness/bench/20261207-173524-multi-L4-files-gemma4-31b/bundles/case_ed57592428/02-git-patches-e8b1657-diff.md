==== git/patches/e8b1657.diff ====
# e8b1657 Ben Osei 2026-09-22T11:50:39+01:00
# sandbox-x: build 3 rc2 under EX-14 (#1157)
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

==== git/infra-serving.HEAD/surfaces.yaml ====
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

