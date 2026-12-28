from pathlib import Path
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from xml.sax.saxutils import escape
import re, json, hashlib, zipfile
ROOT=Path(__file__).resolve().parent
AUTHOR="Ilakkuvaselvi Manoharan"
DATE="2026-12-27"
VERSION="1.0"
# Canonical statements are in the matching Lean sources.
data=[
("01","Biological Agent Liveness","Observation ambiguity and decoder sufficiency",
"Living systems require sustained metabolic and circulatory organization. A distributed-system heartbeat is an analogy for partial observation, not evidence of an external registration service. Model viability by a binary label and observations by arbitrary functions.",
"Given states S, observations O, observe:S→O, and live:S→Bool, ask when a monitor can exactly classify viability.",
"R01.1: If two states x,y have equal observations but different viability labels, no function classify:O→Bool agrees with live at all states. Proof: equality of observations implies equality of classifier outputs by congruence; exact classification then gives equal labels, contradiction. R01.2: If a decoder recovers each state from its observation, define classify(o)=live(decode(o)); the left-inverse identity proves correctness.",
"Distinct states with the same single heartbeat observation can be assigned opposite viability labels in the abstract model. This is a countermodel to universal exact classification from an arbitrary observation, not a medical diagnostic protocol.",
"H01-A: For an experimentally specified physiological state space, a multimodal observation map with explicit time windows could provide rigorously bounded classification error. State distribution, noise and clinical definitions must be specified. A separate empirical validation is required.",
"OpenStax Biology, Biogeochemical Cycles, https://openstax.org/books/biology/pages/46-3-biogeochemical-cycles","16"),
("02","Identity Under Material Replacement","Organizational equivalence versus inventory",
"Organizational identity can be defined in an abstract model independently of material inventory. No mathematical equivalence relation by itself establishes consciousness or identity after death.",
"Let S be states, Q organization labels, org:S→Q. Define x~y iff org(x)=org(y). Study composition of equivalences and distinguish inventory from organization.",
"R02.1: If x~y and y~z, then x~z, by transitivity of equality of labels. R02.2: In S=Nat×Bool choose x=(1,false) and y=(1,true). Their first projections agree while their second projections differ. Thus equality of inventory projection alone does not entail equality of a separate organization projection.",
"The pair witness is a finite countermodel, not a claim about memory transfer. Reflexivity and symmetry also follow from equality, though the Lean source checks the stated transitivity and witness.",
"H02-A: Define experimentally defensible organizational observables and dynamics with continuity under replacement; establish when the chosen relation is a bisimulation. No inference about personal survival is licensed.",
"OpenStax Biology, Biogeochemical Cycles, https://openstax.org/books/biology/pages/46-3-biogeochemical-cycles","27"),
("03","Distributed Clocks and Spacetime Geometry","Positive causal ticks and clock comparison",
"General relativity predicts position-dependent elapsed proper time. For a supported stationary clock in a Schwarzschild exterior, dτ/dt=sqrt(1-r_s/r), r>r_s. A software clock model is not evidence for a physical simulation or computational lag.",
"Let a,b:Nat→Nat be nonnegative discrete tick increments. Define C_a(0)=0 and C_a(n+1)=C_a(n)+a(n).",
"R03.1: If a(n)>0 at every n, then C_a(n+1)>C_a(n), by addition of a positive natural. R03.2: If a(n)≤b(n) for all n, then C_a(n)≤C_b(n) for all n. Induct on n: zero is equal; use the induction hypothesis and the pointwise inequality with monotonicity of addition.",
"Zero increments violate strict step ordering. Matching a single time-rate curve does not identify a metric or a causal continuum; different schedules can yield the same terminal total.",
"H03-A: Construct a locally determined causal event graph and a refinement sequence whose independent clock ratios, redshift and causal observables converge to those of a specified relativistic metric. Prove convergence without encoding the desired observables as inputs.",
"NASA, What Happens When Something Gets Too Close to a Black Hole?, https://science.nasa.gov/universe/black-holes/what-happens-when-something-gets-too-close-to-a-black-hole/","216"),
("04","Black Hole Information Boundaries","Forward-closed directed regions",
"Event horizons are causal boundaries in relativity. A directed reachability model isolates a logical feature of no escape. It does not establish horizon formation, quantum information loss, or a universal garbage collector.",
"Let edge:S→S→Prop be a directed relation and inside:S→Prop. Paths consist of zero or more directed steps. Assume every edge from an inside state ends inside.",
"R04.1: Every path starting inside terminates inside. Proof by path induction: the empty path has the same endpoint; for an appended edge, apply the closure premise to the induction hypothesis. R04.2: If x is inside and y outside, a path from x to y contradicts R04.1. Hence no path exists.",
"An edge from inside directly to outside falsifies the closure premise; deleting or adding such an edge changes reachability. Absence of an outgoing path to an observer is not deletion of information.",
"H04-A: Derive an appropriate forward-closed causal region from a convergent discretization of a known spacetime and show convergence of its boundary to the relevant continuum horizon; separately investigate information accessibility in quantum models.",
"NASA, Black Holes, https://science.nasa.gov/universe/black-holes/ ; NASA, Shedding Light on Black Holes, https://science.nasa.gov/science-research/astrophysics/shedding-light-on-black-holes/","2688"),
("05","Information Preservation Under Disintegration","Exact recovery and collision obstruction",
"Physically persistent constituents need not preserve their original organization. Recovery can be modeled as inversion of an encoding or coarse-graining map, without assuming personal identity survives.",
"Let encode:S→O and decode:O→S. Exact universal recovery is the hypothesis decode(encode(s))=s for all s.",
"R05.1: Exact recovery entails injectivity of encode. If encode(x)=encode(y), apply decode to both sides and use the two left-inverse identities to get x=y. R05.2: For distinct x,y with equal encodings the existence of any exact universal decoder contradicts R05.1.",
"Any mapping of three distinct states into two observation values has a collision; finite exhaustive checks cover 8 encoders and 9 decoders. Global preservation of underlying matter or quantum information is different from recoverability by a particular observer.",
"H05-A: Specify a coarse-graining, noise model and distortion metric for an open physical system; bound the best attainable reconstruction error. Do not interpret an abstract decoder as restoration of consciousness.",
"OpenStax Biology, Biogeochemical Cycles, https://openstax.org/books/biology/pages/46-3-biogeochemical-cycles ; NASA, Black Holes, https://science.nasa.gov/universe/black-holes/","72"),
("06","Quantum Barrier Traversal","A discrete attenuation surrogate",
"Electrons can tunnel through classically forbidden barriers. A thick, one-dimensional rectangular barrier has approximate transmission proportional to exp(-2L sqrt(2m(V-E))/hbar) for V>E. This is a restricted single-particle approximation, not a macroscopic phasing model.",
"Construct an intentionally simplified surrogate: a positive integer layer factor b≥1, thickness n, denominator D(n)=b^n, and qualitative transmission proxy 1/D(n).",
"R06.1: For b≥1, b^n≤b^(n+1), using b^(n+1)=b^n*b and multiplication monotonicity. R06.2: For d>0 and b≥2, d<d*b because d*b≥2d>d. The reciprocal proxy therefore cannot increase and strictly decreases for b≥2 (the checked Lean claims are the denominator inequalities only).",
"If b=1 transmission surrogate is constant; strict decrease cannot be concluded. Neither this surrogate nor the single-particle formula directly models interacting macroscopic solids.",
"H06-A: Compare the surrogate, exact barrier scattering and multi-channel models over a specified parameter regime, derive a quantitative approximation error and distinguish experimental predictions from the surrogate. No known technology enables intact humans or solids to phase through walls.",
"US DOE, DOE Explains...Electrons, https://www.energy.gov/science/doe-explainselectrons ; IceCube, Neutrino Blazar FAQ, https://icecube.wisc.edu/news/neutrino-blazar-faq/","63"),
("07","Emergent Gravitational Geometry","Local flux cancellation as a discrete consistency condition",
"In general relativity stress-energy sources curvature through the Einstein equations. Local conservation is an important consistency condition, but a conserved discrete scalar is insufficient for emergent Einstein dynamics.",
"Consider integer signed node values a,b,c and transfers f,g along a chain. Pair update: (a-f,b+f). Chain update: (a-f,b+f-g,c+g).",
"R07.1: (a-f)+(b+f)=a+b by cancellation. R07.2: (a-f)+(b+f-g)+(c+g)=a+b+c by cancellation of both internal edge transfers. Lean checks exact integer identities, not curvature, stress-energy conservation in a manifold, or a gravitational force.",
"If the second node receives f+1 rather than f, total content increases by one. The model allows negative node values; positivity requires a separate admissible update constraint.",
"H07-A: Construct a locally conservative graph scheme with controlled continuum metric limit, compatible stress-energy and geometric identities, plus consistency, stability and convergence estimates reproducing independently specified Einstein observables.",
"Einstein Online, Gravitation, https://www.einstein-online.info/en/explandict/gravitation/ ; NASA, Gravity & Mechanics, https://science.nasa.gov/learn/basics-of-space-flight/chapter3-4/","3125"),
("08","Internal Language Generation","Gated outputs and non-identifiability",
"Inner speech is an internally experienced linguistic representation; research implicates production, perception and monitoring systems, and the mechanisms vary. An abstract gated output illustrates why an absent external utterance need not imply a unique internal state.",
"Define output(gate,latent):Option Nat as some(latent) when gate is true, and none otherwise. Latent symbols are abstract labels, not a brain model.",
"R08.1: For any x,y, output(false,x)=output(false,y)=none, by definition. R08.2: If output(true,x)=output(true,y), then some(x)=some(y); constructor injectivity gives x=y.",
"Closing the gate conflates x=0 and y=1. Silence gives no unique internal latent in this model. The model does not show that an external speaker, agent or server causes a person's inner voice.",
"H08-A: Connect latent speech representations to independently collected neural and behavioral measurements, test gated-output predictions against plausible competing models and characterize uncertainty.",
"Alderson-Day and Fernyhough, Inner Speech: Development, Cognitive Functions, Phenomenology, and Neurobiology, https://pmc.ncbi.nlm.nih.gov/articles/PMC4538954/ ; Perrone-Bertolotti et al., What is that little voice inside my head?, https://pubmed.ncbi.nlm.nih.gov/24412278/","144")
]
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name="PaperTitle", fontName="Helvetica-Bold", fontSize=18, leading=21, textColor=HexColor("#17314f"), spaceAfter=6))
styles.add(ParagraphStyle(name="MetaX", fontName="Helvetica", fontSize=8.8, leading=10.5, textColor=HexColor("#41546a"), spaceAfter=6))
styles.add(ParagraphStyle(name="SectionX", fontName="Helvetica-Bold", fontSize=11, leading=13, textColor=HexColor("#17314f"), spaceBefore=5, spaceAfter=3, keepWithNext=True))
styles.add(ParagraphStyle(name="BodyX", fontName="Helvetica", fontSize=10.3, leading=15, spaceAfter=3, allowWidows=0, allowOrphans=0))
# Embed a Unicode font for scientific notation.
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
font=Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
if font.exists():
    pdfmetrics.registerFont(TTFont("DS",str(font)))
    styles["BodyX"].fontName="DS"
    styles["BodyX"].fontSize=9.5
    styles["BodyX"].leading=11.8
def pdf(src:Path,dest:Path):
    lines=src.read_text().splitlines()
    story=[]
    for line in lines:
        if not line.strip(): continue
        if line.startswith("# "): story.append(Paragraph(escape(line[2:]),styles["PaperTitle"]))
        elif line.startswith("## "): story.append(Paragraph(escape(line[3:]),styles["SectionX"]))
        else:
            st=styles["MetaX"] if line.startswith(("Author:","Research ID:","Version:","ORCID:","Status:")) else styles["BodyX"]
            story.append(Paragraph(escape(line),st))
    def footer(c,d):
        c.saveState()
        c.setStrokeColor(HexColor("#aebdca")); c.line(45,39,567,39)
        c.setFillColor(HexColor("#41546a")); c.setFont("Helvetica",8)
        c.drawString(45,26,"CSBAD  |  Research manuscript  |  2026-12-27")
        c.drawRightString(567,26,str(d.page)); c.restoreState()
    doc=SimpleDocTemplate(str(dest),pagesize=letter,leftMargin=49,rightMargin=49,topMargin=45,bottomMargin=54,title=lines[0][2:],author=AUTHOR)
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
def write(p,txt): p.parent.mkdir(parents=True,exist_ok=True);p.write_text(txt.strip()+"\n")
for n,title,sub,bg,defs,proof,ce,hyp,ref,count in data:
    id=f"CSBAD-{n}"
    d=ROOT/"modules"/id
    lean_name=f"CSBAD{n}.lean"
    log=(ROOT/"evidence"/f"CSBAD{n}.log").read_text().strip()
    sources=f"../../lean/{lean_name}"
    txt=f"""# {id}: {title}
Author: {AUTHOR}, Independent Researcher
ORCID: https://orcid.org/0009-0008-8073-5416
Research ID: {id} | Version: {VERSION} | Date: {DATE}
Status: Two scoped, kernel-checked mathematical statements; physical/model-building hypothesis open.

## Abstract
{sub}. This paper formalizes two restricted consequences or counterexamples in an abstract mathematical model, and states an independent research objective. The checked statements do not resolve the empirical or foundational hypothesis.

## Theoretical background
{bg}

## Research questions, definitions and assumptions
{defs}

## Reductions, lemmas and proofs
{proof}

## Counterexamples and limitations
{ce}

## Reproducibility and verification evidence
Lean 4.19.0 (commit 6caaee842e94), standard library only. The companion exact source is lean/{lean_name} in the research packet. Run lean lean/{lean_name} from the packet root, or bash tests/verify.sh. The compiler exited successfully; the audit output is reproduced below. Finite independent regression cases: {count}; this tests the model within a finite domain and is not a universal proof.
{log.replace(chr(10),chr(10)+chr(10))}

## Open hypothesis and next research objective
{hyp}

## References
{ref}

## Disclosure and publication
Research direction: Ilakkuvaselvi Manoharan. AI-assisted mathematics, drafting, Lean and tests. No independent expert review or physical validation. CC BY 4.0 intended where eligible; receipts tracked separately.
"""
    write(d/"manuscript.md",txt);pdf(d/"manuscript.md",d/"Research_Paper.pdf")
    write(d/"README.md",f"# {id}\n\n[Editable paper](manuscript.md) | [PDF](Research_Paper.pdf) | [Lean source]({sources}) | [Audit](../../evidence/CSBAD{n}.log).\n\n{sub}.\n\nPhysical hypothesis: open. The two checked results are restricted mathematical statements only.")
    write(d/"CONJECTURES.md",f"# {id}: open hypothesis\n\n{hyp}")
    write(d/"REDUCTIONS.md",f"# {id}: reductions\n\n{proof}")
    write(d/"OPEN_PROBLEMS.md",f"# {id}: limitations and next step\n\n{ce}\n\n{hyp}")
parent=f"""# Computational Spacetime and Biological Agent Dynamics
Author: {AUTHOR}, Independent Researcher
ORCID: https://orcid.org/0009-0008-8073-5416
Research ID: CSBAD | Version: {VERSION} | Date: {DATE}
Status: Public-authorized research program; 16 scoped Lean theorems, 8 open model-building hypotheses.

## Abstract
This program studies eight separable analogies between biological organization, information processing, causal geometry, barrier transmission, local conservation and inner speech. We supply 16 exact supporting statements checked using Lean 4.19.0 and 6,351 finite regression cases. These are elementary, explicitly scoped formal results and counterexamples, not proof of a simulated physical universe, an afterlife, black-hole garbage collection, quantum macroscopic traversal, antigravity, or an external origin of thoughts. Each standalone subpaper includes mathematical definitions, reductions, proofs, an open hypothesis, counterexamples, reproducibility and references.

## Foundational questions and physical boundaries
The owner's questions compare the biological heartbeat and breathing with distributed liveness and power supply, black-hole time dilation with server clocks, horizons with information boundaries, death with material transformation, tunneling with barrier traversal, gravity with mass-energy and emergent geometry, and inner speech with internal language processing. The engineering analogies are research prompts rather than established physical explanations. The original linked videos were not accessible and no claims are attributed to them.

The simplified aerobic respiration reaction is glucose plus six O2 yielding six CO2, six H2O, usable energy and heat. Heartbeats circulate blood, and physiological viability is not equivalent to a single observed heartbeat. Living organisms already consist of quantum matter; decomposition can return material to environmental cycles. Preservation of particles does not imply personal identity or consciousness survives.

For a stationary supported clock outside a nonrotating uncharged black hole, the time-rate factor is sqrt(1-r_s/r), with r_s=2GM/c² and r>r_s. Gravitational time dilation is not evidence of server lag. Black holes absorb causal trajectories crossing the horizon, not all unused matter. Hawking radiation and the information problem motivate separate physical inquiry. General relativity relates spacetime curvature to stress-energy, not just rest mass. Magnetic levitation, acoustic forces, thrust and free fall counteract or alter experienced weight without switching gravity off.

## Eight modular research papers
"""
for n,title,sub,bg,defs,proof,ce,hyp,ref,count in data:
    parent += f"\n## CSBAD-{n}: {title}\n{sub}. {proof}\n\nOpen: {hyp}\n\nRegression: {count} cases. See modules/CSBAD-{n}/manuscript.md and Research_Paper.pdf.\n"
parent+="""
## Verification method and limitations
Run bash tests/verify.sh from the research root with Lean 4.19.0. The compiler verified all 8 files and printed the axioms of each theorem. The final audit found no sorryAx or custom axioms. The only reported axioms are standard propext and Quot.sound on some statements. An initial clock proof failed, was corrected and is preserved as a historical log. There is no Lean proof of the eight open physical hypotheses, independent expert review, or observed empirical validation. The finite regression counts concern defined abstract models.

## References
The individual modules contain references relevant to their backgrounds. Source material: NASA Black Holes (https://science.nasa.gov/universe/black-holes/), Einstein Online (https://www.einstein-online.info/en/explandict/gravitation/), DOE Electrons (https://www.energy.gov/science/doe-explainselectrons), OpenStax Biology, and the peer-reviewed inner-speech review at https://pmc.ncbi.nlm.nih.gov/articles/PMC4538954/.

## AI assistance, authorship and publication metadata
Conceptual research questions and program by Ilakkuvaselvi Manoharan. AI assistance in mathematical exploration, drafting, formalization, and test implementation; no claim of author-only independent review. Public distribution authorized for this program; individual venue review, eligibility, publication and DOI status must be recorded separately. License preference: CC BY 4.0 for eligible manuscripts. Recommended next decisive work: CSBAD-03, CSBAD-04 and CSBAD-07; derive a rigorous graph-to-continuum relativistic model with independent observable comparisons.
"""
write(ROOT/"manuscript.md",parent);pdf(ROOT/"manuscript.md",ROOT/"Research_Paper.pdf")
write(ROOT/"README.md","# CSBAD — Computational Spacetime and Biological Agent Dynamics\n\n[Parent manuscript](manuscript.md) | [PDF](Research_Paper.pdf) | [Lean audit](LEAN_AUDIT.md) | [Publication register](PUBLICATION_RECEIPTS.md)\n\n16 checked supporting statements; 8 open hypotheses; 6,351 finite checks; no physical claim established.\n\n"+"\n".join(f"- [CSBAD-{n}: {title}](modules/CSBAD-{n}/manuscript.md), [PDF](modules/CSBAD-{n}/Research_Paper.pdf)" for n,title,*_ in data))
write(ROOT/"CONJECTURES.md","# Eight open hypotheses\n\n"+"\n\n".join(f"## CSBAD-{x[0]}\n{x[7]}" for x in data))
write(ROOT/"REDUCTIONS.md","# Sixteen scoped theorems\n\n"+"\n\n".join(f"## CSBAD-{x[0]}\n{x[5]}" for x in data))
write(ROOT/"OPEN_PROBLEMS.md","# Open problems\n\nEach hypothesis in CONJECTURES.md remains open; physical validation absent. Prioritize CSBAD-03, 04, and 07. No general simulation claim, relativistic convergence, black-hole information theorem, macroscopic barrier traversal, antigravity, or consciousness persistence is established.")
write(ROOT/"LEAN_AUDIT.md","# Lean audit\n\nLean 4.19.0, commit 6caaee842e94, eight files compiled successfully; #print axioms for each of 16 theorems. Final audit found only standard propext and Quot.sound in some results, no sorryAx or custom axioms. The output and initial corrected failure are preserved in evidence/. Run tests/verify.sh. Finite cases: 6351. No physical hypotheses verified.")
write(ROOT/"experiments"/"README.md","# Model checks\n\nThe exhaustive finite regression probes are in ../tests/test_models.py; results in ../evidence/regression.txt. They are deterministic synthetic model checks, not laboratory or observational results.")
write(ROOT/"PUBLICATION_RECEIPTS.md","# CSBAD publication and verification register\n\nLocal Lean check: passed, 16 statements, 8 files. Synthetic regression: 6351 cases. Author: Ilakkuvaselvi Manoharan; ORCID: 0009-0008-8073-5416.\n\nCanonical public repository/PR and per-venue receipts to be recorded after verified remote writes. SciLayer, Zenodo, alphaXiv, ORCID Works, Google Scholar, arXiv, Figshare: not yet submitted or published. Mathlib/CSLib/LeftToSolve/Formal Conjectures/Formal Papers/TauCeti: no matching eligible target established; do not represent this archive as upstream submission. CCChallenge not applicable (not Collatz research). FractalDynamicsAtlas not applicable. Author attestations where policy requires them remain separate.\n\nNext: quantitative continuum limit, causal horizon correspondence, and conserved flux model comparisons.")
write(ROOT/"RELEASE.md","# CSBAD v1.0\n\n2026-12-27. Eight standalone papers, aggregate manuscript, sixteen Lean-checked restricted results, eight unresolved research hypotheses, 6351 bounded regression checks. Initial clock failure retained, final file repaired. Owner has authorized public research release; no remote venue acceptance, DOI or independent review asserted.")
# Checksum all outputs except the checksum file itself and generated archive.
paths=[p for p in ROOT.rglob("*") if p.is_file() and p.name not in ("SHA256SUMS","CSBAD_Research_Packet.zip")]
write(ROOT/"SHA256SUMS","\n".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT)}" for p in sorted(paths)))
with zipfile.ZipFile(ROOT/"CSBAD_Research_Packet.zip","w",compression=zipfile.ZIP_DEFLATED) as z:
    for p in sorted(paths+[ROOT/"SHA256SUMS"]): z.write(p,p.relative_to(ROOT))
