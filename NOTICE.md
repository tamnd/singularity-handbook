# Notice: where our ideas come from

Most of this handbook retells published mathematics, and each chapter lists the papers it uses. Volume 10 is different, and this notice explains why.

## The anonymous Lean proof

On 6 December 2026, Bhargav Bhatt and János Kollár posted a page at the Institute for Advanced Study:

https://www.math.ias.edu/~bhatt/resolutions/

In their words, "a person who wishes to remain anonymous (at least for now)" sent them Lean code "for a proof of resolution of singularities and semistable reduction in positive and mixed characteristic", and authorized them to share it with the mathematical community. The code is about 4.5 million lines, and they report that it compiled on their computer over several days. The page also has PDF expositions written entirely by an LLM reading the code. Bhatt and Kollár say that they do not guarantee those PDFs are correct or faithful to the code, and that they claim no mathematical contribution to the results.

The author is anonymous, so we cannot thank them by name. We thank them here, and we thank Bhatt and Kollár for making the material public.

## What Volume 10 owes to it

Volume 10, *Resolution of singularities in positive characteristic*, follows the route of that proof. The overall plan comes from there: the normalized link of real seminorms, property (R) and the abstract patching theorem, frames and the triple induction, monomialization, approximate additive flows and stable charts, and the passage from local statements to one blowup. The organization of the volume into those parts follows the same plan.

We read the Lean code and the PDF expositions closely while we wrote Volume 10. The proofs in the volume are our own exposition, and many of them are still incomplete or conditional, as the status line under each statement says. Where a section follows the original closely, it cites it as `[Anon26]` in its list of sources.

We also have to correct something. Some earlier text in this project adapted material from the anonymous proof and then reworded it without saying where it came from. That was wrong. We are adding the credit, and nothing will be reworded to hide where it came from.

Because the expositions on that page were written by an LLM and are not vouched for by anyone, we do not treat them as references. When the handbook relies on a result, it cites a published paper or the Lean code itself.

## Licence

The text of this handbook is under CC BY 4.0 (`LICENSE-CONTENT`), and the builder is under the MIT licence (`LICENSE`). Those licences cover our own work. They grant no rights in the anonymous author's work, which, as far as we know, was shared without a stated licence. The author keeps every right in it. We do not redistribute it.

If you are the author, or you speak for them, and you would like the credit worded differently, or would like us to change or remove something, please open an issue. We will act on it.
