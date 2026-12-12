==== git/patches/eecba67.diff ====
# eecba67 Priya Raman 2026-09-25T18:05:24+01:00
# nb-agent-research: end the comparison, rc2 only (#1202)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -3,10 +3,7 @@
 backends:
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 50}
-      - {backend: atlas9-b2, weight: 50}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/f7a710f.diff ====
# f7a710f Eva Novak 2026-09-18T20:10:38+02:00
# eval-harness-main: back to build 1, rc1 batch done (#1183)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:71d3251e451fc2240285f079d0ed6d7fd2dea74c2d3cd92f5a27d0e1c67f5c29
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc1, weight: 100}
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/f9b1c6c.diff ====
# f9b1c6c Lena Brandt 2026-10-05T20:50:13+01:00
# docs-writer: default route timeout 300s (reconciles emergency change under TS-1580) (#1213)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -13,3 +13,4 @@
   - name: default
     to:
       - {backend: scribe5-b2, weight: 100}
+    timeout_s: 300

==== git/infra-serving.HEAD/surfaces.yaml ====
# ---- surfaces/docs-writer/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  scribe5-b2:
    image: registry.tessellate.internal/models/scribe-5@sha256:cc9845ca4f674e04d5c9986a97e716abf822ecced13c14130cb5798e3f7d3622
  scribe5-b3:
    image: registry.tessellate.internal/models/scribe-5@sha256:ea97cf69f8148a234c7018e7b8ca77e7003635587f5f926d377bc9f021a0163e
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
    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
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
    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
routes:
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
# ---- surfaces/nb-agent-research/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b4:
    image: registry.tessellate.internal/models/atlas-9@sha256:e1bcb6d5f25c5a4622303a5da059a378d1e74a50c42c3cdb3194fde32b49bce7
routes:
  - name: default
    to:
      - {backend: atlas9-b4, weight: 100}
# ---- surfaces/procure-analyst/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  procure9-r5:
    image: registry.tessellate.internal/models/procure-9@sha256:f9a5deba63750a690265a8e7d51de782f6b6474ee38fda54ce99d86ebfa8b601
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
    image: registry.tessellate.internal/models/atlas-9@sha256:e1bcb6d5f25c5a4622303a5da059a378d1e74a50c42c3cdb3194fde32b49bce7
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
    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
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
    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
routes:
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
    retries: 2
    timeout_s: 300

