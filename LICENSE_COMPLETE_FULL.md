# Amperite — Complete License Documentation

**Project:** Amperite
**Repository:** https://github.com/ordercomplete/amperite-basalt
**Maintainer:** Andrii K ([@ordercomplete](https://github.com/ordercomplete))
**Last updated:** 2026-12-16

> This document identifies the license applicable to original Amperite
> contributions and records third-party components and their license
> obligations. It is a project licensing notice, not a legal opinion or
> a certification that every file has been audited.

## 1. Amperite — original project contributions

**Copyright notice for original work authored by the project maintainer:**

`Copyright (c) 2026 Andrii K (ordercomplete)`

**License:** MIT
**SPDX identifier:** `MIT`

The MIT License applies to original work in this repository that is
authored by Andrii K and is not identified as third-party material or as
a contribution owned by another person. This includes original
Amperite-specific code, optimizations, build/integration work,
documentation, and configuration to the extent those materials are
original works authored by the relevant rightsholder.

The MIT notice does **not** claim ownership of Basalt, Strata, ggml,
llama.cpp, Infernix, NInfer, exllamav3, model weights, or any other
third-party material. A file-specific license, copyright notice, or
third-party license takes precedence for the material it covers.

The copyright notice above must not be read as a claim that Andrii K
owns every file in the repository. Copyright in third-party components
and independently authored contributions remains with their respective
rightsholders.

### MIT License terms for original Amperite work

```text
MIT License

Copyright (c) 2026 Andrii K (ordercomplete)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### Contributions from other developers

The project may accept community contributions in the future. Unless a
separate written agreement says otherwise:

- A contributor retains copyright in their own contribution.
- The contributor grants a license under the MIT License for inclusion and distribution with Amperite. The MIT license applies to the contribution by permission of the contributor, not by assignment of ownership to Andrii K.
- A pull request or Git commit does not assign copyright to Andrii K.
- Before a contribution is merged, the project should obtain explicit
  written confirmation from the contributor that they have the right
  to submit it and agree to license that contribution under the MIT
  License for inclusion and distribution with Amperite.
- No copyright assignment or transfer of ownership to Andrii K is implied.
- Contributors must have the right to submit the material and must
  identify third-party code, generated material, or other restrictions
  that apply to it.
- A contribution must not remove or overwrite existing third-party
  copyright or license notices.

This section describes the project's intended inbound contribution
policy; it does not itself prove that any particular contributor has
accepted those terms. The repository includes a `CONTRIBUTING.md` file
that requires contributors to agree to MIT licensing before submitting
a pull request. See `CONTRIBUTING.md` section "License" for the exact
wording contributors must accept.

## 2. Third-party components

Third-party components remain under their respective upstream licenses.
The MIT license for original Amperite work does not replace, override,
or relicense those components.

The attributions below summarize the component inventory recorded in the
project documentation. **For every redistributed source file, retain the exact copyright, license, patent, and attribution notices present in the corresponding upstream revision.** Do not use this summary to replace or simplify notices embedded in source files.

| Component | Upstream source | License | Recorded attribution / handling |
|-----------|-----------------|---------|--------------------------------|
| Basalt | https://github.com/jesdga95/basalt | MIT | The project inventory identifies Jesús Gulfo. Preserve the exact upstream notice(s) from the revision used; do not assume all contributors are copyright holders. |
| Strata | https://github.com/Niko1221/Strata | MIT | The project inventory identifies Niko1221. Preserve the exact upstream notice(s) from the revision used. |
| ggml | https://github.com/ggml-org/ggml | MIT | Preserve the upstream `The ggml authors` notice and any file-specific notices. |
| llama.cpp | https://github.com/ggml-org/llama.cpp | MIT | Preserve the exact notices in the upstream revision and in each copied/adapted file. The project inventory records commit `3cf03257f219afbe7334045ff7c6a06ac68c627d` for identified extracted material. |
| Infernix | https://github.com/Wallawalla47/Infernix | Apache-2.0 | Preserve exact upstream notices. The project inventory's attribution to "Ian Ranson" must be verified against the pinned upstream source and file headers before publishing. |
| NInfer | https://github.com/Neroued/ninfer | Apache-2.0 | Preserve exact upstream notices for the revision and files actually used. The project inventory identifies Neroued; verify exact copyright wording upstream. |
| exllamav3 | https://github.com/turboderp-org/exllamav3 | MIT | The project inventory identifies Turboderp. Preserve the exact upstream notice(s) from the revision used. |

### Detailed file-level attribution

The following attribution details are extracted from the project's source documentation (`src/THIRD_PARTY_LICENSES`) and identify specific files adapted from each component:

#### Infernix (Apache-2.0)

**Adapted files from Infernix:**
- `src/ops/qsa/qsa_prompt.cu` — int8 prompt-attention kernel: per-warp 16-cell tiles with one merge, k-step query ordering, exact int8 widening to FP16
- `src/kernels/cuda/gdn_prompt.cu` — chunked gated delta rule adapting Infernix's chunked formulation
- `src/kernels/cuda/dense_ops.cu` (gdn_gating_proj) — GDN a/b projection with fused gating, adapting Infernix's bf16_gdn_gating_proj_gemm_mma
- `src/kernels/cuda/gqa_attn.cu` — int8-cache prompt attention adapting Infernix's fast int8 prompt kernel
- `src/kernels/cuda/window_gemm*.cu` — decode-window products adapting Infernix's launch protocol
- `src/kernels/cuda/window_gemm_sliced.cuh` — FP8 decode-window product adapting Infernix's fp8_a16_sliced_k_mma

**License:** Apache License, Version 2.0 (full text below)

#### NInfer (Apache-2.0)

**Adapted files from NInfer:**
- `src/vision/video.cpp` — video input adaptation: decode guards, frame counting, timestamp handling
- `src/dense/`, `src/models/qwen35/` — dense stack and Qwen3.8-27B model following NInfer's Qwen3.5 dense execution (commit 13ebb92f6f) as reference design
- `src/kernels/cuda/dense_ops.cu`, `src/kernels/cuda/gqa_attn.cu` — DFlash 2 block drafter flow, gated attention, GDN output gate
- `src/program/serve/batch_plan.hpp` — batch rounds' draft cost model adapting NInfer's speculative cost model

**License:** Apache License, Version 2.0 (full text below)

#### Other components

Additional components documented in the source inventory include:
- **DeepSeek-V4.1 chat encoding** — from Hugging Face
- **ERNIE-5.5-Flash-Preview** — from Baidu
- **ExLlamaV3** (commit bd1f5191) — EXL3 weight format
- **FFmpeg declarations** — vision/ffmpeg_abi.hpp
- **ingine-batch** (Apache-2.0) — from satellitedown
- **llama.cpp gguf-py** — tools/ggufq.py
- **marked** — JavaScript markdown parser
- **stb_image** v2.30 — src/vision/stb_image.h
- **sushi** (commit 1334bb2d) — STQ PAIR1 weight format

**Note:** For these components, the legally significant source is the corresponding upstream LICENSE/NOTICE files and the `src/THIRD_PARTY_LICENSES` inventory. This document is not a self-contained complete registry of all licenses.

For complete attribution details, see `src/THIRD_PARTY_LICENSES`.

### Verified upstream copyright notices (checked 2026-12-16)

The following copyright notices were verified against the actual upstream LICENSE files on GitHub:

| Component | Verified copyright notice | Source |
|-----------|---------------------------|--------|
| **Basalt** | `Copyright (c) 2026 Jesús Gulfo` | https://github.com/jesdga95/basalt/blob/main/LICENSE |
| **Strata** | `Copyright (c) 2026 Niko1221 and the Strata contributors` | https://github.com/Niko1221/Strata/blob/main/LICENSE |
| **Infernix** | Apache-2.0 (no explicit copyright holder line in LICENSE) | https://github.com/Wallawalla47/Infernix/blob/main/LICENSE |
| **NInfer** | Apache-2.0 (no explicit copyright holder line in LICENSE) | https://github.com/Neroued/ninfer/blob/master/LICENSE |

**Notes:**
- **Basalt:** The upstream LICENSE contains only `Copyright (c) 2026 Jesús Gulfo` — no "and contributors" wording.
- **Strata:** The upstream LICENSE contains `Copyright (c) 2026 Niko1221 and the Strata contributors` — "and contributors" is present.
- **Infernix:** The LICENSE file contains the standard Apache-2.0 text without an explicit copyright holder line. The GitHub repository description mentions it "grew from NInfer" but does not name a specific copyright holder. The project inventory's attribution to "Ian Ranson" remains **unverified** and should not be published as a copyright-holder statement.
- **NInfer:** The LICENSE file contains the standard Apache-2.0 text without an explicit copyright holder line. The GitHub repository and README identify "Neroued" as the author, but this is not in the LICENSE file itself.

For MIT-licensed third-party material, the applicable upstream copyright notice and the MIT permission terms must travel together in copies or substantial portions as required by that license. This consolidated document is not permission to delete upstream notices from source files.

### Third-party license texts

The MIT license terms reproduced in Section 1 are the standard MIT terms. For MIT-licensed third-party components, the relevant upstream copyright notice(s) must accompany those terms in the distributed source or other copies/substantial portions as required by the MIT license. The notices are not replaced by the Amperite copyright notice.

Infernix and NInfer are identified in the project inventory as Apache-2.0 components. The Apache License, Version 2.0 terms are reproduced below once and apply to those components where the upstream files are in fact licensed under Apache-2.0. Include this license text with distributions containing those components, and retain applicable upstream notices.

### Apache License, Version 2.0 Terms

```text
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS
```

### Apache-2.0 handling requirements

When distributing Apache-2.0 source or derivative works, comply with the
license, including (as applicable):

1. Provide recipients a copy of the Apache License, Version 2.0.
2. Cause modified files to carry prominent notices stating that the
   files were changed.
3. Retain applicable upstream copyright, patent, trademark, and
   attribution notices.
4. If the upstream work includes a `NOTICE` file, reproduce the
   relevant notices in one of the locations permitted by Apache-2.0
   section 4(d).

A general statement in this document does not replace file-level notices
or an upstream `NOTICE` file. Do not add an Apache header to an
unrelated file merely because the repository contains Apache-licensed
code.

### Modified Apache-2.0 files requiring change notices

Per Apache-2.0 Section 4(b), the following files adapted from Infernix or NInfer must carry prominent notices stating that they were modified by Amperite. This is a **release-time checklist item** — verify each file before distribution:

**From Infernix:**
- [ ] `src/ops/qsa/qsa_prompt.cu` — modified for int8 prompt-attention
- [ ] `src/kernels/cuda/gdn_prompt.cu` — modified for chunked gated delta rule
- [ ] `src/kernels/cuda/dense_ops.cu` (gdn_gating_proj) — modified for GDN a/b projection
- [ ] `src/kernels/cuda/gqa_attn.cu` — modified for int8-cache prompt attention
- [ ] `src/kernels/cuda/window_gemm*.cu` — modified for decode-window products
- [ ] `src/kernels/cuda/window_gemm_sliced.cuh` — modified for FP8 decode-window

**From NInfer:**
- [ ] `src/vision/video.cpp` — modified for video input handling
- [ ] `src/kernels/cuda/dense_ops.cu`, `src/kernels/cuda/gqa_attn.cu` — modified for DFlash 2 flow
- [ ] `src/program/serve/batch_plan.hpp` — modified for draft cost model

**Architectural references (not code copies):**
The following directories follow NInfer's design patterns but do not contain copied code; they are listed here for attribution completeness:
- `src/dense/`, `src/models/qwen35/` — dense stack following NInfer's Qwen3.5 dense execution architecture (reference design, not code adaptation)

**Recommended notice format:**
```cpp
// Modified by Amperite (c) 2026 Andrii K
// Licensed under Apache-2.0; original notices retained.
// Changes: [brief description]
```

**Note:** If the original source file contains an author's copyright header, preserve it — do not replace it with this template. This template is for files where no specific upstream author is identified in the LICENSE.

**Note:** These notices are required **only when distributing** modified files. During development, the project's internal `src/THIRD_PARTY_LICENSES` file serves as the attribution record.

## 3. Component lineage and technical references

The project inventory describes a code lineage of NInfer → Infernix → Amperite for some CUDA functionality. This lineage should be asserted only for files whose provenance has been verified. Where Amperite copied code from Infernix that itself contains NInfer-derived code, preserve the applicable notices from both relevant upstream sources.

The inventory also references QTIP, Mad Shift (MS), and LoopCD as research/algorithm references. A citation to a paper or description of an algorithm does not, by itself, grant a license to copy implementation code, datasets, figures, or other protected material. Any copied implementation must be separately inventoried and licensed.

## 4. Model weights and external assets

Model weights are not represented as being licensed by the MIT license
for Amperite. The project documentation states that model weights are
not distributed in this repository and that users obtain them separately.

Each model, tokenizer, dataset, adapter, and other external asset is
subject to its own license and terms. Consult `MODELS_LICENSES.md` for
the model-specific inventory. Do not assume that permission to use
Amperite grants permission to download, use, modify, or redistribute any
model weights.

If model weights or other assets are later bundled with a release,
update the inventory and include the applicable license terms and
notices before distribution.

## 5. Scope, trademarks, and project identity

The MIT license grants rights in the covered copyrighted work. It does
not grant permission to use a person's or organization's trademarks,
logos, product names, or branding except as allowed by applicable law.

The name **Amperite**, its logo, and associated branding are not granted
for unrestricted use by this software license. This statement does not
claim that a trademark registration exists. Any separate trademark
rights depend on applicable law and any registrations or prior rights.

## 6. No warranty; no additional promises

The MIT and Apache-2.0 license texts contain their own warranty
disclaimers and limitations of liability. Nothing in this summary
expands the warranties or obligations of upstream authors, contributors,
or maintainers.

The project makes no representation in this document that every
third-party file, generated artifact, model, dependency, or binary has
been exhaustively audited. Compliance depends on the actual contents of
each release and on retaining all notices required by the applicable
licenses.

## 7. Release and maintenance checklist

Before publishing a source or binary release:

- [ ] Confirm the exact upstream revision/commit for each third-party
      component.
- [ ] Verify each component's actual upstream `LICENSE`, `NOTICE`, and
      file-level copyright headers.
- [ ] Keep the original notices in copied and modified files.
- [ ] Add prominent change notices to modified Apache-2.0 files where
      required.
- [ ] Include the complete MIT and Apache-2.0 license texts with the
      distribution where applicable.
- [ ] Include relevant upstream `NOTICE` attributions, if any.
- [ ] Verify that `MODELS_LICENSES.md` accurately describes model
      weights and external assets; do not imply that model weights are
      covered by the Amperite MIT license.
- [ ] Ensure community contributions have an explicit, recorded MIT
      licensing basis and that contributors had the right to submit them.
- [ ] Check that release archives contain this document and all
      required third-party notices.

## 8. Attribution summary

| Component | License | Rights holder / notice handling |
|-----------|---------|--------------------------------|
| Original Amperite work by Andrii K | MIT | `Copyright (c) 2026 Andrii K (ordercomplete)` |
| Basalt | MIT | Preserve exact upstream notice(s); inventory identifies Jesús Gulfo |
| Strata | MIT | Preserve exact upstream notice(s); inventory identifies Niko1221 |
| ggml | MIT | Preserve `The ggml authors` and applicable file-level notices |
| llama.cpp | MIT | Preserve exact upstream and file-level notices |
| Infernix | Apache-2.0 | Preserve exact upstream notices; verify any named copyright holder before stating it |
| NInfer | Apache-2.0 | Preserve exact upstream notices; inventory identifies Neroued |
| exllamav3 | MIT | Preserve exact upstream notice(s); inventory identifies Turboderp |
| Model weights and external assets | Varies | Governed by each model/asset's own license |

---

**Maintainer:** Andrii K ([@ordercomplete](https://github.com/ordercomplete))
**Repository:** https://github.com/ordercomplete/amperite-basalt
**Document purpose:** License identification, attribution, and release-compliance guidance.