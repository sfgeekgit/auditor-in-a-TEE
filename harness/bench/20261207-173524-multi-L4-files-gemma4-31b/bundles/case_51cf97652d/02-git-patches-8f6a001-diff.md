==== git/patches/8f6a001.diff ====
# 8f6a001 Daniel Cho 2026-10-09T03:05:52-07:00
# sandbox-x: default route timeout 3600s (reconciles emergency change under TS-1646) (#1229)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -7,4 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b4, weight: 100}
-    timeout_s: 1800
+    timeout_s: 3600

==== git/patches/9a64979.diff ====
# 9a64979 Priya Raman 2026-09-21T12:00:26+01:00
# nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#1186)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/a5d1721.diff ====
# a5d1721 Marcus Oyelaran 2026-10-07T13:50:57+02:00
# procure-analyst: default route timeout to 120s (for tender searches) (#1223)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -8,3 +8,4 @@
     to:
       - {backend: procure9-r5, weight: 100}
     retries: 2
+    timeout_s: 120

==== git/patches/a7dbbbe.diff ====
# a7dbbbe Marcus Oyelaran 2026-09-16T11:30:22+02:00
# procure-analyst: r5 pilot, twelve seats (replaces the r5 shadow) (#1179)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -6,7 +6,10 @@
   procure9-r5:
     image: registry.tessellate.internal/models/procure-9@sha256:f9a5deba63750a690265a8e7d51de782f6b6474ee38fda54ce99d86ebfa8b601
 routes:
+  - name: canary-r5
+    match: {header: x-tsl-user, in_file: canary-users.txt}
+    to:
+      - {backend: procure9-r5, weight: 100}
   - name: default
     to:
       - {backend: procure9-r4, weight: 100}
-    mirror: {backend: procure9-r5, percent: 10}
diff --git a/surfaces/procure-analyst/canary-users.txt b/surfaces/procure-analyst/canary-users.txt
--- a/surfaces/procure-analyst/canary-users.txt
+++ b/surfaces/procure-analyst/canary-users.txt
@@ -0,0 +1,13 @@
+# procure-9 r5 pilot (TS-1472)
+d.moreno
+d.iqbal
+m.silva
+m.ivanova
+z.delgado
+l.wong
+s.mendes
+m.khan
+n.nguyen
+m.chen
+b.lopez
+g.schmidt

==== git/patches/acfca9a.diff ====
# acfca9a Rui Santos 2026-08-11T10:21:26+01:00
# surfaces: initial routes for sandbox-x (#1149)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/ae82fb0.diff ====
# ae82fb0 Rui Santos 2026-08-11T10:14:02+01:00
# surfaces: initial routes for support-agent (#1143)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/afba590.diff ====
# afba590 Marcus Oyelaran 2026-09-29T11:00:56+02:00
# procure-analyst: r5 is the default (#1204)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -1,15 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  procure9-r4:
-    image: registry.tessellate.internal/models/procure-9@sha256:c8cddcf83c36e0a8349d666c1f60561f578c9d1587a6fb51f78a227161b85814
   procure9-r5:
     image: registry.tessellate.internal/models/procure-9@sha256:f9a5deba63750a690265a8e7d51de782f6b6474ee38fda54ce99d86ebfa8b601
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
-# procure-9 r5 pilot (TS-1472)
-b.reyes
-d.iqbal
-m.silva
-m.ivanova
-z.delgado
-l.wong
-s.mendes
-m.khan
-n.nguyen
-m.chen
-b.lopez
-g.schmidt
+# none

==== git/patches/b7d15ef.diff ====
# b7d15ef Clara Ferreira 2026-09-21T12:20:08+01:00
# forge-assist: rc2 dogfood canary, 42 seats (replaces the build 2 pilot) (#1191)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,13 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
 routes:
-  - name: canary-b2
+  - name: canary-rc2
     match: {header: x-tsl-user, in_file: canary-users.txt}
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}
diff --git a/surfaces/forge-assist/canary-users.txt b/surfaces/forge-assist/canary-users.txt
--- a/surfaces/forge-assist/canary-users.txt
+++ b/surfaces/forge-assist/canary-users.txt
@@ -1,9 +1,43 @@
-# build 2 pilot seats (TS-1420)
-l.hussain
-n.varga
+# rc2 dogfood seats (TS-1534)
+o.haddad
+e.holm
+a.khan
+i.kaur
+a.mendes
+s.mendes
+u.vargas
+a.mbeki
+f.oduya
+j.morales
+j.dubois
+h.bianchi
+c.adeyemi
+d.morales
+d.vieira
+g.perez
+b.petrov
+b.unger
 a.mensah
-g.perez
-a.mendes
-a.mbeki
-r.santos
-m.nilsen
+j.feld
+s.kaur
+j.ivanova
+k.adeyemi
+p.raman
+a.lopez
+b.tanaka
+f.moreau
+l.vargas
+m.hoffmann
+d.engel
+y.okafor
+c.moreno
+j.silva
+v.costa
+d.cho
+e.vargas
+a.bhatt
+j.adeyemi
+h.yamamoto
+s.lindqvist
+n.schmidt
+c.ferreira

==== git/patches/b7f1654.diff ====
# b7f1654 Ben Osei 2026-09-22T11:50:22+01:00
# sandbox-x: build 3 rc2 under EX-14 (#1193)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}
     timeout_s: 1800

==== git/patches/b93881c.diff ====
# b93881c Clara Ferreira 2026-09-06T12:10:47+01:00
# forge-assist: hand a build 2 pilot seat to a teammate (#1165)
diff --git a/surfaces/forge-assist/canary-users.txt b/surfaces/forge-assist/canary-users.txt
--- a/surfaces/forge-assist/canary-users.txt
+++ b/surfaces/forge-assist/canary-users.txt
@@ -1,5 +1,5 @@
 # build 2 pilot seats (TS-1420)
-n.castillo
+l.hussain
 n.varga
 a.mensah
 g.perez

==== git/patches/b963d1a.diff ====
# b963d1a Clara Ferreira 2026-09-22T14:20:11+01:00
# triage-bot: two retries on the default route (#1195)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}
+    retries: 2

==== git/patches/b9f0331.diff ====
# b9f0331 Omar Haddad 2026-10-05T10:10:55-04:00
# support-agent: build 3 rc2 is the default (#1217)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/c4442cd.diff ====
# c4442cd Rui Santos 2026-08-11T10:49:08+01:00
# surfaces: initial routes for procure-analyst (#1152)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  procure9-r4:
+    image: registry.tessellate.internal/models/procure-9@sha256:c8cddcf83c36e0a8349d666c1f60561f578c9d1587a6fb51f78a227161b85814
+routes:
+  - name: default
+    to:
+      - {backend: procure9-r4, weight: 100}

==== git/patches/cfdc3aa.diff ====
# cfdc3aa Rui Santos 2026-08-11T10:07:57+01:00
# surfaces: initial routes for triage-bot (#1138)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/d18adb6.diff ====
# d18adb6 Hiro Tanaka 2026-09-02T23:05:31+09:00
# eval-harness-main: build 2 regression batch (#1155)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b2, weight: 100}

==== git/patches/d1be70c.diff ====
# d1be70c Rui Santos 2026-08-11T10:42:37+01:00
# surfaces: initial routes for docs-writer (#1144)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  scribe5-b2:
+    image: registry.tessellate.internal/models/scribe-5@sha256:cc9845ca4f674e04d5c9986a97e716abf822ecced13c14130cb5798e3f7d3622
+routes:
+  - name: default
+    to:
+      - {backend: scribe5-b2, weight: 100}

==== git/patches/d4ac804.diff ====
# d4ac804 Clara Ferreira 2026-09-22T11:20:16+01:00
# forge-assist: hand an rc2 canary seat to a teammate (#1194)
diff --git a/surfaces/forge-assist/canary-users.txt b/surfaces/forge-assist/canary-users.txt
--- a/surfaces/forge-assist/canary-users.txt
+++ b/surfaces/forge-assist/canary-users.txt
@@ -8,7 +8,7 @@
 u.vargas
 a.mbeki
 f.oduya
-j.morales
+p.pires
 j.dubois
 h.bianchi
 c.adeyemi

==== git/patches/d8d1a4a.diff ====
# d8d1a4a Marcus Oyelaran 2026-09-15T12:40:40+02:00
# procure-analyst: shadow 10% of default traffic to r5 until the pilot (answers dropped) (#1174)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -3,7 +3,10 @@
 backends:
   procure9-r4:
     image: registry.tessellate.internal/models/procure-9@sha256:c8cddcf83c36e0a8349d666c1f60561f578c9d1587a6fb51f78a227161b85814
+  procure9-r5:
+    image: registry.tessellate.internal/models/procure-9@sha256:f9a5deba63750a690265a8e7d51de782f6b6474ee38fda54ce99d86ebfa8b601
 routes:
   - name: default
     to:
       - {backend: procure9-r4, weight: 100}
+    mirror: {backend: procure9-r5, percent: 10}

==== git/patches/e07c60a.diff ====
# e07c60a Rui Santos 2026-08-11T10:00:50+01:00
# surfaces: initial routes for forge-assist (#1148)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/e536679.diff ====
# e536679 Priya Raman 2026-10-07T10:30:33+01:00
# nb-agent-research: atlas-9 build 4 under EX-14 (#1224)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
+  atlas9-b4:
+    image: registry.tessellate.internal/models/atlas-9@sha256:e1bcb6d5f25c5a4622303a5da059a378d1e74a50c42c3cdb3194fde32b49bce7
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b4, weight: 100}

==== git/patches/e8185bc.diff ====
# e8185bc Clara Ferreira 2026-10-07T10:50:56+01:00
# support-agent: one retry on the default route (#1225)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b3rc2, weight: 100}
+    retries: 1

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
# docs-writer: default route timeout 300s (reconciles emergency change under TS-1599) (#1216)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -13,3 +13,4 @@
   - name: default
     to:
       - {backend: scribe5-b2, weight: 100}
+    timeout_s: 300

==== git/infra-serving.HEAD/surfaces.yaml ====
# ---- ci/lint-routes.yaml
on: pull_request
run: yamllint==1.35.1 surfaces/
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
    retries: 2
    timeout_s: 1200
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

