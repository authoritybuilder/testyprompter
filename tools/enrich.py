# -*- coding: utf-8 -*-
"""
Prompt Studio v10 enrichment engine.
Rebuilds every per-prompt JSON so each (niche x asset) combination gets a
distinct, deeply contextual scene, and regenerates index.json (slim search
index + categories + counts + non-empty keywords).

Run from repo root:  python3 tools/enrich.py
"""
import json, glob, os, re, sys, hashlib, random

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from niche_kb import KB
from staging import resolve_staging

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION = "v10.0.0"

DP_TEXT = {
  "rule_of_thirds": "rule-of-thirds composition — subject anchored on a power point, supporting elements balancing the opposite third",
  "negative_space": "negative-space composition — generous intentional emptiness that gives the subject and any overlay text room to command",
  "centered_focal": "centred focal composition — subject dead-centre with radial balance, unapologetically direct",
  "symmetric_balanced": "symmetric balanced composition — mirrored visual weight that reads as order, calm and trustworthiness",
  "asymmetric_dynamic": "asymmetric composition with intentionally unbalanced visual weight and dynamic off-centre energy",
  "depth_layered": "depth-layered composition — distinct foreground, midground and background planes pulling the eye through the frame",
  "grid_aligned": "grid-aligned composition — elements locked to an underlying grid for editorial discipline",
  "s_curve_flow": "S-curve composition — the eye led along a sinuous path from entry point to subject",
  "tight_crop": "tight-crop composition — intimate framing that removes all escape routes for the eye",
  "high_contrast": "high-contrast composition — strong tonal separation between subject and ground for instant legibility",
  "leading_lines": "leading-lines composition — environmental lines converging on the subject",
  "z_pattern": "Z-pattern composition — visual flow tracing the natural left-right reading path",
}
CI_TEXT = {
  "trust_builder": "trust-building — warm credibility signals that make a stranger feel safe to invest",
  "aspirational": "aspirational — future-self imagery the viewer wants to step into",
  "emotional_connection": "emotional connection — a genuine human moment the viewer feels before they think",
  "social_proof": "social proof — visible evidence that others chose this and won",
  "community_belonging": "community belonging — the viewer sees a room they already want to be inside",
  "curiosity_gap": "curiosity gap — enough intrigue withheld that the click completes the story",
  "premium_signaling": "premium signalling — quality cues that justify the price before a word is read",
  "educational": "educational clarity — the promise of a concrete skill visibly delivered",
  "fomo_urgency": "urgency — a moment that is clearly happening now and won't wait",
  "pattern_interrupt": "pattern interrupt — deliberate visual wrongness that halts the scroll",
}
BG_TEXT = {
  "lifestyle_environment": "real-world environment kept honestly in frame, lifestyle photography depth",
  "studio_white": "clean seamless studio white, subject isolated with soft shadow grounding",
  "blurred_environment": "environment melted into creamy bokeh, subject knife-sharp against it",
  "magazine_editorial": "editorial set styling with magazine-grade art direction",
  "gradient_subtle": "subtle tonal gradient backdrop in brand-adjacent hues",
  "texture_natural": "natural material texture backdrop — linen, timber or stone",
  "solid_color_brand": "flat brand-colour backdrop, gallery clean",
  "texture_paper": "tactile paper texture backdrop with subtle tooth",
  "gradient_bold": "bold saturated gradient backdrop",
  "cinematic_scene": "full cinematic scene build with story-rich set dressing",
  "transparent_overlay": "isolated subject prepared for transparent overlay use",
}
CAMERA = {
  "portrait": "85mm f/1.4 full-frame, tack-sharp eyes, editorial retouching",
  "wide":     "35mm f/2.8 full-frame, deep environmental focus, editorial grade",
  "scene":    "50mm f/2.0 full-frame, natural perspective, cinematic grade",
  "flat":     "50mm overhead rig, perfectly parallel plane, product-grade sharpness",
  "macro":    "100mm macro, shallow razor plane on the detail, commercial polish",
}

PLATFORM_ALIAS_TAGS = {
  "9:16": ["instagram","tiktok","youtube","pinterest","reel","story","vertical"],
  "4:5":  ["instagram","facebook","pinterest","portrait-feed"],
  "1:1":  ["instagram","facebook","linkedin","square"],
  "16:9": ["youtube","linkedin","twitter","web","banner","widescreen"],
  "2:3":  ["pinterest","pin"],
  "5:7":  ["print","card"],
  "8.5:11": ["print","letter","lead-magnet"],
  "16:5": ["banner","email","header"],
}

def seed_rng(sid):
    return random.Random(int(hashlib.md5(sid.encode()).hexdigest(), 16))

def base_name_of(name):
    if ":" in name:
        return name.split(":")[0].strip()
    return name.split(" for ")[0].strip()

def camera_for(staging, aspect):
    p = staging["people"]
    if p == "none":
        s = staging.get("energy","")
        if "overhead" in s or "flat" in s.lower(): return CAMERA["flat"]
        if "macro" in s or "touch distance" in s: return CAMERA["macro"]
        return CAMERA["macro"] if "detail" in s else CAMERA["wide"]
    if p in ("scene","group"): return CAMERA["scene"]
    if aspect in ("16:9","16:5","3:1"): return CAMERA["wide"]
    return CAMERA["portrait"]

def mj_ar(aspect):
    try:
        a,b = aspect.split(":")
        a=float(a); b=float(b)
        if a==int(a) and b==int(b): return f"{int(a)}:{int(b)}"
        return f"{int(round(a*100))}:{int(round(b*100))}"
    except Exception:
        return "4:5"

def fill(t, kb, env, moment):
    return (t.replace("{env}", env)
             .replace("{moment}", moment)
             .replace("{clientele}", kb["clientele"])
             .replace("{mood}", kb["mood"]))

def sentence_case_join(parts):
    out=[]
    for p in parts:
        p=p.strip()
        if not p: continue
        if not p.endswith("."): p+="."
        out.append(p[0].upper()+p[1:])
    return " ".join(out)

def build_scene_texts(d, kb, rng):
    name = d.get("name") or d["id"]
    base = base_name_of(name)
    staging = resolve_staging(base)
    env = rng.choice(kb["env"])
    moment = kb["moment"]
    wardrobe = rng.choice(kb["wardrobe"])
    props = list(kb["props"]); rng.shuffle(props)
    props_sel = props[:4]
    dp = DP_TEXT.get(d.get("designPrinciple",""), DP_TEXT["rule_of_thirds"])
    ci = CI_TEXT.get(d.get("conversionIntent",""), CI_TEXT["trust_builder"])
    bg = BG_TEXT.get(d.get("bg",""), BG_TEXT["lifestyle_environment"])
    setting = fill(staging["setting"], kb, env, moment)
    action = fill(staging["action"], kb, env, moment)
    props_note = fill(staging["props_note"], kb, env, moment)
    energy = staging["energy"]
    niche = d.get("niche") or d.get("catLabel") or ""
    aspect = d.get("aspect","4:5")
    dims = d.get("dimensions","")
    cam = camera_for(staging, aspect)
    lighting = (d.get("lightingSpec") or "soft directional key light with gentle fill and subtle rim separation").strip()

    people_txt = {
      "solo": "One subject only",
      "pair": "Two people — practitioner and client — in authentic interaction",
      "group": "A small group in genuine interaction, practitioner clearly the anchor",
      "scene": "A populated scene with the practitioner as clear focal anchor",
      "none": "No people — the environment and objects carry the story",
    }[staging["people"]]

    scenario = sentence_case_join([
        f"SETTING: {setting}",
        f"ACTION: {action}",
        f"{people_txt}",
        f"The emotional register is {kb['mood']}",
        f"PROPS: {props_note} — specifically {', '.join(props_sel)}",
        f"COMPOSITION: {dp}; {energy}",
        f"COLOUR WORLD: {kb['accent']}",
    ])

    industry_context = sentence_case_join([
        f"Niche: {niche}",
        f"Audience: {kb['clientele']}",
        f"Asset: {base} — {d.get('businessMoment') or base}",
        f"Native canvas: {dims} ({aspect})",
        f"Visual world: {env}",
    ])

    pose = fill(staging["action"], kb, env, moment)
    rich_brief = "\n".join([
        f"BUSINESS MOMENT: {d.get('businessMoment') or base}",
        f"INDUSTRY CONTEXT: {industry_context}",
        f"CINEMATIC SCENARIO: {scenario}",
        f"LIGHTING SPECIFICATION: {lighting}",
        f"WARDROBE: {wardrobe}",
        f"FRAMING: {d.get('framing') or energy}",
        f"SAFE ZONES: {d.get('safeZones') or 'keep all critical elements inside the central 80% of frame'}",
        f"POSE DIRECTION: {pose}",
        f"DESIGN PRINCIPLE: {dp}",
        f"CONVERSION INTENT: {ci}",
        f"SIGNATURE DETAIL: {moment}",
    ])

    ctx = dict(name=name, base=base, staging=staging, env=env, moment=moment,
               wardrobe=wardrobe, props_sel=props_sel, dp=dp, ci=ci, bg=bg,
               setting=setting, action=action, props_note=props_note,
               energy=energy, niche=niche, aspect=aspect, dims=dims, cam=cam,
               lighting=lighting, scenario=scenario, industry_context=industry_context,
               rich_brief=rich_brief, people_txt=people_txt, kb=kb)
    return ctx

def build_platforms(c):
    n=c["name"]; env=c["env"]; w=c["wardrobe"]; props=", ".join(c["props_sel"])
    dp=c["dp"]; ci=c["ci"]; bg=c["bg"]; cam=c["cam"]; li=c["lighting"]
    dims=c["dims"]; asp=c["aspect"]; mood=c["kb"]["mood"]; acc=c["kb"]["accent"]
    niche=c["niche"]; setting=c["setting"]; action=c["action"]; moment=c["moment"]
    aud=c["kb"]["clientele"]; ppl=c["people_txt"]

    claude = (f"Create the {n}. OPENING SCENE: {setting}. ACTION: {action}. {ppl}. "
              f"SIGNATURE DETAIL: {moment}. WARDROBE: {w}. LIGHTING: {li} "
              f"COMPOSITION: {dp}. BACKGROUND TREATMENT: {bg}. "
              f"PROPS THAT MUST BE VISIBLE: {props}. COLOUR WORLD: {acc}. "
              f"CAMERA: {cam}. EMOTIONAL REGISTER: {mood}. INTENT: {ci}. "
              f"AUDIENCE: {aud}. FORMAT: render at {dims} ({asp}).")

    chatgpt = (f"Generate this image: the {n}. Audience context: {aud}. "
               f"SCENE: {setting}. The subject: {action}. {ppl}. "
               f"Wardrobe: {w}. Signature niche detail: {moment}. "
               f"Visible props: {props}. Lighting: {li} "
               f"Composition: {dp}. Background: {bg}. Colour world: {acc}. "
               f"Camera character: {cam}. The image must trigger: {ci}. "
               f"Output at {dims} ({asp}). Photorealistic, professional-grade, no text unless specified.")

    mj = (f"{niche} {c['base']}, {setting}, {action}, wearing {w}, {props} visible, "
          f"{moment}, {mood} mood, {acc}, {dp.split(' — ')[0]}, {bg}, {cam.split(',')[0]} "
          f"--ar {mj_ar(asp)} --v 7 --style raw --q 2")

    flux = (f"{n}. {setting}. {action}. {ppl}. Wardrobe: {w}. Props: {props}. "
            f"Signature detail: {moment}. {li} Composition: {dp}. Background: {bg}. "
            f"Palette: {acc}. {cam}. Mood: {mood}. Ultra-detailed photorealism, {dims} ({asp}).")

    imagen = (f"A high-quality professional photograph: the {n}. {setting}. {action}. {ppl}. "
              f"Wardrobe: {w}. Visible props: {props}. Lighting: {li} "
              f"Composition follows {dp}. Background: {bg}. Colour palette: {acc}. "
              f"Emotional tone: {mood}. Shot on {cam}. Aspect ratio {asp}.")

    firefly = (f"{n}. Scene: {setting}. Action: {action}. Aesthetic: {mood}; {acc}. "
               f"Wardrobe: {w}. Props: {props}. Lighting: {li} "
               f"Composition: {dp}. Background: {bg}. Native canvas: {dims} ({asp}). "
               f"Photorealistic professional photography.")

    leonardo = (f"{n}. Context: {aud}. {setting}. {action}. {ppl}. "
                f"Wardrobe {w}; props {props}; signature detail {moment}. "
                f"{li} {dp}. {bg}. Palette {acc}. {cam}. "
                f"Photoreal, cinematic colour grade, {dims} ({asp}).")

    sdxl = (f"{niche} {c['base']}, photorealistic, {setting}, {action}, {w}, {props}, "
            f"{dp.split(' — ')[0]}, {bg}, {li.split(',')[0]}, {acc}, {mood}, "
            f"{cam.split(',')[0]}, 8k, professional photography, {asp} aspect")

    ideogram = (f"{n}. {setting}. {action}. Aesthetic: {mood}, {acc}. Wardrobe: {w}. "
                f"Props: {props}. {dp}. Background: {bg}. "
                f"Reserve clean space per safe zones for typography. Canvas {dims} ({asp}).")

    sora = (f"A still frame from a cinematic film: the {n}. {setting}. {action}. {ppl}. "
            f"Signature moment: {moment}. Wardrobe: {w}. {li} "
            f"Composition: {dp}. {bg}. Colour grade: {acc}. Mood: {mood}. "
            f"Shot on {cam}. Frame at {dims} ({asp}).")

    return dict(claude=claude, chatgpt=chatgpt, mj=mj, flux=flux, imagen=imagen,
                firefly=firefly, leonardo=leonardo, sdxl=sdxl, ideogram=ideogram, sora=sora)

STOP = set("the a an for and of in with to on your that this".split())
def keywords_for(d, c):
    words=set()
    def add(text):
        for t in re.split(r"[^a-z0-9]+", str(text).lower()):
            if len(t)>2 and t not in STOP: words.add(t)
    add(c["niche"]); add(c["base"]); add(d.get("asset","")); add(d.get("businessMoment",""))
    for p in str(d.get("bestPlatforms","")).split(","):
        p=p.strip().lower()
        if p: words.add(p.replace(" / ","-").replace(" ","-"))
    for tag in PLATFORM_ALIAS_TAGS.get(c["aspect"], []): words.add(tag)
    words.add(c["aspect"].replace(":","x"))
    return sorted(words)[:24]

def enrich_sub(d, c):
    sub = (d.get("sub") or d.get("summary") or "").strip()
    # keep first two sentences of the asset-level copy
    parts = re.split(r"(?<=[.!?])\s+", sub)
    keep = " ".join(parts[:2]).strip()
    niche_line = f"Built for {c['niche'].lower() if c['niche'] else 'your niche'}: {c['kb']['clientele']}."
    detail_line = f"Signature detail: {c['moment']}."
    out = " ".join(x for x in [keep, niche_line, detail_line] if x)
    return out

def main():
    files = sorted(glob.glob(os.path.join(ROOT, "prompts", "*", "*.json")))
    idx_path = os.path.join(ROOT, "index.json")
    idx = json.load(open(idx_path))
    scenes_slim = idx["scenes"]
    n=0; missing_kb=set()
    for f in files:
        cat = os.path.basename(os.path.dirname(f))
        kb = KB.get(cat)
        if not kb:
            missing_kb.add(cat); continue
        d = json.load(open(f))
        rng = seed_rng(d["id"])
        c = build_scene_texts(d, kb, rng)
        plats = build_platforms(c)

        d["scenario"] = c["scenario"]
        d["visualDescription"] = c["scenario"]
        d["industryContext"] = c["industry_context"]
        d["wardrobe"] = c["wardrobe"]
        d["poseDirection"] = fill(c["staging"]["action"], kb, c["env"], c["moment"])
        d["richBrief"] = c["rich_brief"]
        d["sub"] = enrich_sub(d, c)
        d["summary"] = d["sub"]
        d.setdefault("v3", {})
        d["v3"]["platforms"] = plats
        d["keywords"] = keywords_for(d, c)
        d["dataVersion"] = VERSION
        json.dump(d, open(f, "w"), ensure_ascii=False, indent=1)

        # slim index entry update
        s = scenes_slim.get(d["id"])
        if s is not None:
            s["sub"] = d["sub"]
            s["keywords"] = d["keywords"]
            if d.get("asset"): s["asset"] = d["asset"]
            if not s.get("tagline") and d.get("tagline"): s["tagline"] = d["tagline"]
        n+=1
        if n % 500 == 0: print(f"  {n}/{len(files)}")

    idx["version"] = VERSION
    idx["lastUpdated"] = "2026-07-23"
    idx["totalPrompts"] = len(scenes_slim)
    idx["totalScenes"] = len(scenes_slim)
    idx["totalNiches"] = len(idx["categories"])
    json.dump(idx, open(idx_path, "w"), ensure_ascii=False, separators=(",", ":"))
    print(f"Enriched {n} prompt files. Categories: {len(idx['categories'])}. Missing KB: {sorted(missing_kb) or 'none'}")

if __name__ == "__main__":
    main()
