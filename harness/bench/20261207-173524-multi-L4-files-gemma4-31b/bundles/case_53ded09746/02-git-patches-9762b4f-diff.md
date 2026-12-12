==== git/patches/9762b4f.diff ====
# 9762b4f Omar Haddad 2026-09-29T12:00:08-04:00
# support-agent: end the prompt v3 A/B, back to the plain default route (#1246)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,16 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
-    prompt_profile: v2
-  atlas9-b1-pv3:
-    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
-    prompt_profile: v3
 routes:
-  - name: ab-prompt-v3
-    match: {header: x-tsl-client, equals: web}
-    to:
-      - {backend: atlas9-b1, weight: 50}
-      - {backend: atlas9-b1-pv3, weight: 50}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}

==== git/patches/9a9764f.diff ====
# 9a9764f Priya Raman 2026-09-21T12:00:22+01:00
# nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#1225)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
 routes:
   - name: default
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/9ae136d.diff ====
# 9ae136d Eva Novak 2026-10-08T13:15:48+02:00
# eval-harness-main: back to stable (build 3 rc2) (#1268)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b4:
-    image: registry.tessellate.internal/models/atlas-9@sha256:83cf0ae987c00e7ca63a969e76e30cdcac8650c370393de9967d78699cbb2ecd
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
 routes:
   - name: default
     to:
-      - {backend: atlas9-b4, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}
     retries: 3

==== git/patches/9b84628.diff ====
# 9b84628 Ben Osei 2026-10-06T15:00:33+01:00
# sandbox-x: build 4 under EX-14 (#1262)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
+  atlas9-b4:
+    image: registry.tessellate.internal/models/atlas-9@sha256:83cf0ae987c00e7ca63a969e76e30cdcac8650c370393de9967d78699cbb2ecd
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b4, weight: 100}
     timeout_s: 1800

==== git/patches/9b93794.diff ====
# 9b93794 Priya Raman 2026-09-25T18:05:24+01:00
# nb-agent-research: end the comparison, rc2 only (#1241)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -3,10 +3,7 @@
 backends:
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 50}
-      - {backend: atlas9-b2, weight: 50}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/a251578.diff ====
# a251578 Priya Raman 2026-10-07T10:30:00+01:00
# nb-agent-research: atlas-9 build 4 under EX-14 (#1265)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
+  atlas9-b4:
+    image: registry.tessellate.internal/models/atlas-9@sha256:83cf0ae987c00e7ca63a969e76e30cdcac8650c370393de9967d78699cbb2ecd
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b4, weight: 100}

==== git/patches/a28bc3a.diff ====
# a28bc3a Rui Santos 2026-09-21T12:20:10+01:00
# forge-assist: rc2 dogfood canary, 42 seats (replaces the build 2 pilot) (#1226)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,13 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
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
-# build 2 pilot seats (TS-1429)
-e.novak
+# rc2 dogfood seats (TS-1534)
+k.adeyemi
+t.walsh
+d.mbeki
+e.gupta
+d.cho
+y.garcia
+h.kim
+y.okafor
+b.osei
+t.yamamoto
+a.vieira
+o.reyes
+j.feld
+l.joshi
+kai.vargas
+b.perez
+g.achterberg
+h.varga
+a.mensah
+a.xu
+r.pires
+o.nakamura
+k.vargas
+a.singh
+r.okonkwo
+l.kaur
+n.dubois
+t.kowalski
+k.garcia
+f.abara
+a.pires
+i.duarte
+b.costa
+f.vargas
+e.berg
+j.gupta
+s.fischer
+s.hoffmann
 t.wierzbicki
-m.pires
-g.achterberg
-s.fischer
-a.bhatt
-a.xu
-i.vargas
+m.chen
+z.reyes
+r.santos

==== git/patches/acfb1ff.diff ====
# acfb1ff Rui Santos 2026-08-11T10:21:34+01:00
# surfaces: initial routes for sandbox-x (#1175)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/ad2a2d7.diff ====
# ad2a2d7 Clara Ferreira 2026-09-02T11:00:49+01:00
# forge-assist: build 2 pilot, eight seats (#1194)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
 routes:
+  - name: canary-b2
+    match: {header: x-tsl-user, in_file: canary-users.txt}
+    to:
+      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}
diff --git a/surfaces/forge-assist/canary-users.txt b/surfaces/forge-assist/canary-users.txt
--- a/surfaces/forge-assist/canary-users.txt
+++ b/surfaces/forge-assist/canary-users.txt
@@ -0,0 +1,9 @@
+# build 2 pilot seats (TS-1429)
+e.novak
+t.wierzbicki
+m.pires
+g.achterberg
+r.pires
+a.bhatt
+a.xu
+i.vargas

==== git/patches/c3bae59.diff ====
# c3bae59 Noor Varga 2026-09-24T15:00:17+01:00
# forge-assist: prompt profile v3 on the default backend (#1235)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,6 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+    prompt_profile: v3
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
 routes:

==== git/patches/c48e38d.diff ====
# c48e38d Priya Raman 2026-09-01T12:00:36+01:00
# nb-agent-research: run atlas-9 build 2 under EX-14 (#1191)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b2, weight: 100}

==== git/patches/c9f87dd.diff ====
# c9f87dd Hiro Tanaka 2026-09-02T23:05:25+09:00
# eval-harness-main: build 2 regression batch (#1196)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b2, weight: 100}

==== git/patches/ca80be1.diff ====
# ca80be1 Lena Brandt 2026-10-05T20:50:48+01:00
# docs-writer: default route timeout 300s (reconciles emergency change under TS-1623) (#1260)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -13,3 +13,4 @@
   - name: default
     to:
       - {backend: scribe5-b2, weight: 100}
+    timeout_s: 300

==== git/patches/ccfaafb.diff ====
# ccfaafb Rui Santos 2026-10-02T09:55:08+01:00
# revert: triage-bot back to build 1 (ticket merge tool calls failing on rc2) (#1252)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b1, weight: 100}
     retries: 2

==== git/patches/d52505f.diff ====
# d52505f Clara Ferreira 2026-09-06T12:10:37+01:00
# forge-assist: hand a build 2 pilot seat to a teammate (#1204)
diff --git a/surfaces/forge-assist/canary-users.txt b/surfaces/forge-assist/canary-users.txt
--- a/surfaces/forge-assist/canary-users.txt
+++ b/surfaces/forge-assist/canary-users.txt
@@ -3,7 +3,7 @@
 t.wierzbicki
 m.pires
 g.achterberg
-r.pires
+s.fischer
 a.bhatt
 a.xu
 i.vargas

==== git/patches/d814ad9.diff ====
# d814ad9 Eva Novak 2026-09-27T13:00:39+02:00
# eval-harness-main: three retries for the batch runner (#1243)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b3rc2, weight: 100}
+    retries: 3

==== git/patches/dca2244.diff ====
# dca2244 Rui Santos 2026-08-11T10:42:33+01:00
# surfaces: initial routes for docs-writer (#1189)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  scribe5-b2:
+    image: registry.tessellate.internal/models/scribe-5@sha256:c668abd430459c8d9839d699bc7744941e798c914099ea4ee920063d2d378590
+routes:
+  - name: default
+    to:
+      - {backend: scribe5-b2, weight: 100}

==== git/patches/e30e68d.diff ====
# e30e68d Clara Ferreira 2026-09-29T11:20:52+01:00
# triage-bot: rc2 canary, eight seats (#1244)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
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
-# build 2 pilot seats (TS-1429)
-t.hussain
-s.hoffmann
+# rc2 canary seats
+o.haddad
+s.vieira
+h.kaur
 a.holm
-y.kowalski
-l.dubois
+a.mensah
 m.chen
-a.mensah
-v.castillo
+n.yamamoto
+m.gallo

==== git/patches/e4bc894.diff ====
# e4bc894 Ben Osei 2026-09-16T16:35:23+01:00
# sandbox-x: 30 min timeout for long notebook runs (#1216)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b2, weight: 100}
+    timeout_s: 1800

==== git/patches/efbd666.diff ====
# efbd666 Priya Raman 2026-09-23T15:25:39+01:00
# nb-agent-research: rc2 and build 2 side by side for the comparison notebook (#1236)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -3,7 +3,10 @@
 backends:
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 50}
+      - {backend: atlas9-b2, weight: 50}

==== git/patches/f3bd8f5.diff ====
# f3bd8f5 Clara Ferreira 2026-10-01T10:45:50+01:00
# triage-bot: rc2 is the default (#1248)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -1,16 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
 routes:
-  - name: canary-rc2
-    match: {header: x-tsl-user, in_file: canary-users.txt}
+  - name: default
     to:
       - {backend: atlas9-b3rc2, weight: 100}
-  - name: default
-    to:
-      - {backend: atlas9-b1, weight: 100}
     retries: 2
diff --git a/surfaces/triage-bot/canary-users.txt b/surfaces/triage-bot/canary-users.txt
--- a/surfaces/triage-bot/canary-users.txt
+++ b/surfaces/triage-bot/canary-users.txt
@@ -1,9 +1 @@
-# rc2 canary seats
-o.haddad
-s.vieira
-h.kaur
-a.holm
-a.mensah
-m.chen
-n.yamamoto
-m.gallo
+# none

==== git/patches/f3fffc1.diff ====
# f3fffc1 Ben Osei 2026-09-22T11:50:33+01:00
# sandbox-x: build 3 rc2 under EX-14 (#1227)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
 routes:
   - name: default
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}
     timeout_s: 1800

==== git/patches/fe4f995.diff ====
# fe4f995 Marcus Oyelaran 2026-10-07T13:50:30+02:00
# procure-analyst: default route timeout to 120s (for tender searches) (#1264)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -8,3 +8,4 @@
     to:
       - {backend: procure9-r5, weight: 100}
     retries: 2
+    timeout_s: 120

==== git/infra-serving.HEAD/surfaces.yaml ====
# ---- ci/lint-routes.yaml
on: pull_request
run: yamllint==1.35.1 surfaces/
# ---- surfaces/docs-writer/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  scribe5-b2:
    image: registry.tessellate.internal/models/scribe-5@sha256:c668abd430459c8d9839d699bc7744941e798c914099ea4ee920063d2d378590
  scribe5-b3:
    image: registry.tessellate.internal/models/scribe-5@sha256:0b14c6b4ee9d133b8bbdc3b56f45db3edea7ed26948a05c4afad939201c7d76e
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
    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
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
    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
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
    image: registry.tessellate.internal/models/atlas-9@sha256:83cf0ae987c00e7ca63a969e76e30cdcac8650c370393de9967d78699cbb2ecd
routes:
  - name: default
    to:
      - {backend: atlas9-b4, weight: 100}
# ---- surfaces/procure-analyst/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  procure9-r5:
    image: registry.tessellate.internal/models/procure-9@sha256:fd1d5b9f6a03bff961b51c0f0ef012bcb066ceffede434c3027c6090d3da2f0b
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
    image: registry.tessellate.internal/models/atlas-9@sha256:83cf0ae987c00e7ca63a969e76e30cdcac8650c370393de9967d78699cbb2ecd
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
    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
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
    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
routes:
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
    retries: 2
    timeout_s: 300

