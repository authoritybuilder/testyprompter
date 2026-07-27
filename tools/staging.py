# -*- coding: utf-8 -*-
"""
Asset staging layer — how each asset type stages the niche's world.
Each entry: setting (how the env is used/overridden), action (what the subject does),
props_note (asset-specific prop treatment), people ('solo'|'pair'|'group'|'none'|'scene'),
energy (compositional energy note).
`setting` and `action` may contain {env},{moment},{clientele},{mood} placeholders
filled from the niche KB.
"""

STAGING = {
# ------- stock / brand photo set (abp-*) -------
"Hero Image": dict(
    setting="a wide, cinematic view of {env}, styled so the brand's world reads instantly",
    action="the subject stands confidently in their element, {moment}",
    props_note="signature props arranged to tell the story at a glance",
    people="solo", energy="wide establishing frame with clear negative space for a headline"),
"About Page Portrait": dict(
    setting="an environmental portrait inside {env}, personal details kept honestly in frame",
    action="relaxed three-quarter pose, genuine mid-conversation warmth toward camera — the face a stranger decides to trust",
    props_note="one or two personal signature props close to hand",
    people="solo", energy="intimate portrait distance, background softly supporting"),
"Lifestyle Shot": dict(
    setting="a candid slice of the working day inside {env}",
    action="caught genuinely mid-task — {moment} — unaware of the camera",
    props_note="working props in authentic, imperfect use",
    people="solo", energy="documentary candid energy, natural imperfection kept"),
"Social Background": dict(
    setting="an atmospheric, softly-defocused rendering of {env} designed to sit behind overlay text",
    action="no dominant subject; the environment itself carries the brand mood",
    props_note="recognisable niche props as soft background shapes",
    people="none", energy="low visual noise, generous clear zones for text overlay"),
"Celebration Moment": dict(
    setting="{env} at its brightest moment",
    action="an authentic win being celebrated — {moment} — joy caught mid-burst",
    props_note="evidence of the achievement visible in frame",
    people="pair", energy="dynamic, emotionally peaked, motion in the frame"),
"Blog Header": dict(
    setting="an editorial composition of {env} with clear headline air on one side",
    action="subject focused and publication-poised, engaged with the work not the lens",
    props_note="topic-signalling props arranged with editorial restraint",
    people="solo", energy="wide 16:9 editorial banner with disciplined negative space"),
"Product Mockup": dict(
    setting="a styled surface within {env} used as a staging ground",
    action="the branded product or deliverable presented hero-centre, hands optionally styling it",
    props_note="the offer itself is the hero; niche props support in shallow focus",
    people="none", energy="clean commercial styling, tactile realism"),
"Workspace Image": dict(
    setting="the honest working heart of {env}",
    action="tools of the trade mid-use, the chair perhaps just left",
    props_note="every prop earns its place — the workspace tells the method",
    people="none", energy="overhead or three-quarter workspace study, ordered but alive"),

# ------- authority / speaking -------
"Stage Hero": dict(
    setting="a keynote stage with the niche's audience filling the soft-focus dark beyond the spotlight",
    action="mid-keynote conviction, gesture open toward the audience, message landing",
    props_note="confidence monitor or slide glow hinting the signature framework",
    people="scene", energy="low-angle authority, spotlight against theatre dark"),
"Keynote Hero": dict(
    setting="a conference main-stage moment, brand-lit screen behind",
    action="commanding the stage at the talk's peak line",
    props_note="event branding subtly visible, clicker in hand",
    people="scene", energy="hero-scale stage presence"),
"Conference Stage": dict(
    setting="a full conference stage with audience heads silhouetted in the foreground",
    action="delivering the insight the room came for",
    props_note="stage set and screen carrying the topic",
    people="scene", energy="depth through silhouetted foreground rows"),
"Panel Authority": dict(
    setting="a panel table under event lighting, name cards and mics set",
    action="leaning in to make the defining point while co-panellists turn to listen",
    props_note="name card, mic, and note card in frame",
    people="group", energy="the moment the panel tilts toward one voice"),
"Panel Discussion": dict(
    setting="an industry panel mid-exchange",
    action="fielding the audience question everyone wanted asked",
    props_note="lavalier mics and branded backdrop",
    people="group", energy="candid inter-panel dynamics"),
"Quiet Authority": dict(
    setting="a restrained corner of {env}, dressed down to essentials",
    action="stillness and direct, unhurried eye contact that needs no performance",
    props_note="a single meaningful prop, nothing else",
    people="solo", energy="minimalist power, generous negative space"),
"Authority Headshot": dict(
    setting="a clean professional backdrop with a hint of {env} in soft depth",
    action="direct-to-camera credibility, micro-smile of someone consulted often",
    props_note="wardrobe carries the authority; props stay out",
    people="solo", energy="tight editorial headshot crop"),

# ------- teaching / delivery -------
"Workshop in Action": dict(
    setting="{env} rearranged for a hands-on workshop, materials mid-use",
    action="guiding participants through the signature exercise, {moment}",
    props_note="workshop materials visibly annotated by real hands",
    people="group", energy="over-shoulder immersion in live teaching"),
"Executive Workshop": dict(
    setting="a boardroom converted to a working session, walls earning their keep",
    action="facilitating senior leaders through the framework at the wall",
    props_note="frameworks on glass, executive notepads in play",
    people="group", energy="senior-room facilitation gravity"),
"Online Coaching": dict(
    setting="a camera-ready desk within {env}, ring light halo and tidy frame depth",
    action="mid-session on screen, gesturing to make the point land through the lens",
    props_note="second screen showing the client's work",
    people="solo", energy="webcam-native warmth, eye-line to lens"),
"Office Hours": dict(
    setting="an open-door corner of {env} set for drop-in conversations",
    action="listening hard to one member's question, pen paused above paper",
    props_note="queue of question cards or open chat visible",
    people="pair", energy="accessible expert energy, casual formality"),
"Intimate 1": dict(
    setting="two chairs pulled close in the quietest corner of {env}",
    action="a one-on-one breakthrough in progress, {moment}",
    props_note="shared notebook or worksheet between the chairs",
    people="pair", energy="close-quarters trust, shallow depth of field"),
"Strategy Session Image": dict(
    setting="a working table in {env} layered with the client's real materials",
    action="mapping the plan together, marker mid-stroke on the decisive arrow",
    props_note="strategy artefacts annotated and honest",
    people="pair", energy="collaborative lean-in over the work"),
"Group Coaching Circle": dict(
    setting="chairs arranged in an open circle within {env}",
    action="holding the circle's attention as one member shares a win",
    props_note="circle-shared materials on laps and floor",
    people="group", energy="egalitarian circle geometry, warm cross-light"),
"Breakthrough Moment": dict(
    setting="{env} at the exact moment the work works",
    action="{moment} — the realisation visible on the client's face",
    props_note="the artefact of the breakthrough in frame",
    people="pair", energy="emotionally peaked, caught not posed"),
"Cohort Photo": dict(
    setting="the full cohort gathered in {env}, arranged loose and genuine",
    action="the group mid-laugh a half-second after the formal shot",
    props_note="cohort identifier — banner, workbooks or matching lanyards",
    people="group", energy="belonging made visible"),
"Retreat Hero": dict(
    setting="a destination retreat setting that elevates {env} into escape",
    action="the group or leader in restorative focus, horizon in frame",
    props_note="retreat schedule or shared meal traces",
    people="scene", energy="aspirational wide with breathing room"),
"Workshop Delivery": dict(
    setting="{env} staged for a full-day intensive",
    action="mid-delivery at the front, participants heads-down in the exercise",
    props_note="workbooks open to visibly used pages",
    people="group", energy="teaching command with student immersion"),
"Workshop Materials": dict(
    setting="a styled flat-lay or table-scape of the session's materials within {env}",
    action="hands arranging the final workbook onto the set",
    props_note="printed frameworks, pens and name cards in brand order",
    people="none", energy="anticipation of the room about to fill"),
"Signature Method Image": dict(
    setting="the signature framework rendered large — wall, board or screen — inside {env}",
    action="presenting the method's decisive step with owner's pride",
    props_note="the framework diagram legible enough to intrigue",
    people="solo", energy="intellectual-property showcase"),
"Live Event": dict(
    setting="a live event room at capacity, staged and lit",
    action="working the room at peak energy, {moment}",
    props_note="event branding and audience engagement visible",
    people="scene", energy="event-scale production value"),
"Online Session": dict(
    setting="a broadcast-quality desk setup within {env}",
    action="mid-call with the grid of faces reflected faintly on glasses or screen",
    props_note="professional mic and considered background depth",
    people="solo", energy="remote-first intimacy done properly"),
"Mentoring Moment": dict(
    setting="a quiet mentoring corner of {env}",
    action="passing hard-won judgment kindly, mentee taking real notes",
    props_note="the mentee's work between them, respected",
    people="pair", energy="generational knowledge transfer"),
"Hot Seat": dict(
    setting="one chair centre-circle in {env}, the group's attention converged",
    action="coaching one member through their block in front of the room",
    props_note="the member's real challenge on the board behind",
    people="group", energy="focused collective pressure, supportive"),
"Coaching Session": dict(
    setting="a session in progress inside {env}",
    action="{moment}",
    props_note="session tools in honest use",
    people="pair", energy="professional intimacy"),

# ------- consulting -------
"Client Onsite": dict(
    setting="the client's own premises, consultant embedded in their operational reality",
    action="observing the real workflow with respectful, note-taking attention",
    props_note="site context and consultant's field kit",
    people="pair", energy="boots-on-ground credibility"),
"Boardroom Hero": dict(
    setting="a glass-walled boardroom, materials distributed, screen live",
    action="holding the head of the table mid-recommendation",
    props_note="bound deliverables and a decisive slide",
    people="group", energy="executive-altitude authority"),
"Boardroom Strategy": dict(
    setting="a boardroom deep in a working session, jackets off",
    action="standing at the wall translating analysis into a decision",
    props_note="strategy materials annotated in real time",
    people="group", energy="decisions being forged"),
"Strategy Whiteboard": dict(
    setting="a floor-to-ceiling whiteboard in {env} dense with structured thinking",
    action="marker in motion at the pivotal connection",
    props_note="frameworks, arrows and one circled conclusion",
    people="solo", energy="visible intellect at work"),
"Discovery Audit": dict(
    setting="an audit in progress across the client's materials in {env}",
    action="cross-referencing findings with forensic care",
    props_note="documents tabbed, laptop analysis open",
    people="solo", energy="diagnostic thoroughness"),
"Findings Reveal": dict(
    setting="a presentation moment, findings deck at the key chart",
    action="letting the decisive data point land in silence",
    props_note="the one chart that changes the roadmap",
    people="group", energy="revelation managed professionally"),
"Solution Reveal": dict(
    setting="the before/after of the client's problem staged side by side",
    action="unveiling the solution with quiet confidence",
    props_note="both states visible for contrast",
    people="pair", energy="transformation evidence"),
"Sprint in Action": dict(
    setting="a sprint room mid-cycle — board dense, timer running",
    action="orchestrating the team through the day's critical task",
    props_note="kanban and burndown honest with work",
    people="group", energy="controlled urgency"),
"Methodology Image": dict(
    setting="the proprietary methodology rendered as a large clean diagram in {env}",
    action="presenting the system that makes results repeatable",
    props_note="the framework as intellectual centrepiece",
    people="solo", energy="system-not-luck positioning"),
"Case Study Hero": dict(
    setting="the client-result story staged with its proof in frame",
    action="presenting the outcome with the numbers legible",
    props_note="before/after metrics and client artefact",
    people="solo", energy="evidence-first storytelling"),
"Executive Coaching": dict(
    setting="a discreet senior-level session in {env} at dusk-calm",
    action="the question that stops the executive mid-sentence",
    props_note="leather folio and protected-hour calendar",
    people="pair", energy="confidential peer-level gravity"),
"Site Tour": dict(
    setting="walking the client's site, pointing out what others miss",
    action="mid-stride observation with the client following the gesture",
    props_note="site context and practical kit",
    people="pair", energy="applied expertise in motion"),
"Quarterly Review": dict(
    setting="a review table with the quarter's numbers printed and honest",
    action="walking the client through trend, cause and next move",
    props_note="charts annotated by hand",
    people="pair", energy="accountable rhythm"),
"Whitepaper Cover": dict(
    setting="an editorial still-life composing the topic's artefacts within {env}",
    action="no subject; the composition argues the thesis",
    props_note="research artefacts arranged with journal-cover discipline",
    people="none", energy="serious-publication gravitas"),
"Industry Report Cover": dict(
    setting="a data-forward editorial composition, chart motifs and topic artefacts",
    action="composition communicates rigour at a glance",
    props_note="report-worthy artefacts in considered grid",
    people="none", energy="annual-report polish"),
"Industry Insight": dict(
    setting="a thought-leadership scene inside {env}",
    action="pausing mid-analysis at the insight worth publishing",
    props_note="the data or artefact prompting the insight",
    people="solo", energy="editorial thought-capture"),

# ------- sales / offers -------
"Programme Sales Hero": dict(
    setting="the programme's promise staged visually inside {env}",
    action="embodying the after-state the programme delivers, {moment}",
    props_note="programme materials styled as desirable object",
    people="solo", energy="offer-page hero conviction"),
"Booking Page Hero": dict(
    setting="a welcoming, low-barrier scene of {env} at its most approachable",
    action="open posture that says the next conversation is safe and useful",
    props_note="calendar or consult setting subtly present",
    people="solo", energy="threshold-lowering warmth"),
"Sales Page Hero": dict(
    setting="the offer's transformation staged as a single readable scene",
    action="the after-state lived, not claimed",
    props_note="proof artefacts quietly in frame",
    people="solo", energy="conversion-page centrepiece"),
"Welcome Hero": dict(
    setting="{env} opened up in welcome, light forward",
    action="greeting energy at the exact moment of arrival",
    props_note="onboarding materials ready and personal",
    people="solo", energy="first-touch warmth"),
"Toolkit Hero": dict(
    setting="the complete toolkit arranged as an irresistible flat-lay within {env}",
    action="hands placing the final component",
    props_note="every included piece visible and labelled by design",
    people="none", energy="value made countable"),
"Resource Hero": dict(
    setting="the resource library staged in {env} — abundance organised",
    action="one resource pulled and open to a genuinely useful page",
    props_note="depth of materials in ordered rows",
    people="none", energy="depth-of-value showcase"),
"Testimonial Backdrop": dict(
    setting="a softly-held scene of {env} composed to sit behind a client quote",
    action="ambient authenticity, no competing subject",
    props_note="niche texture at low visual volume",
    people="none", energy="quote-first supporting canvas"),
"Trust Section": dict(
    setting="the credibility artefacts of {env} composed as quiet proof",
    action="results and credentials arranged without shouting",
    props_note="proof props — results, credentials, press",
    people="none", energy="understated conviction"),
"Event Announcement": dict(
    setting="the upcoming event's venue or setup staged with anticipation",
    action="final preparations frozen at the exciting moment",
    props_note="date-and-place details given clean space",
    people="none", energy="save-the-date urgency"),
"Launch Visual": dict(
    setting="launch-day staging of {env}, everything ready",
    action="the moment before doors open, breath held",
    props_note="launch assets aligned and lit",
    people="solo", energy="countdown electricity"),

# ------- email / nurture -------
"Email Banner": dict(
    setting="a slim cinematic band of {env} composed for inbox width",
    action="one clear focal gesture reading instantly at small size",
    props_note="single prop story, no clutter",
    people="solo", energy="wide-thin banner discipline"),
"Welcome Email": dict(
    setting="the warmest corner of {env} at arrival light",
    action="welcome gesture mid-motion",
    props_note="new-member artefacts personalised",
    people="solo", energy="inbox-first warmth"),
"Newsletter Header": dict(
    setting="a masthead-worthy composition of {env}",
    action="editorial stillness with recurring-ritual comfort",
    props_note="issue-consistent visual anchors",
    people="none", energy="weekly-ritual identity"),
"Email Header": dict(
    setting="a clean header band of {env}",
    action="brand mood at a glance",
    props_note="minimal signature props",
    people="none", energy="scannable brand presence"),
"Email Digest": dict(
    setting="a curated desk scene of the week's best, arranged in {env}",
    action="selection being made with editorial care",
    props_note="curation artefacts in tidy rows",
    people="none", energy="curated-for-you feeling"),
"Email Broadcast": dict(
    setting="broadcast-moment staging in {env}",
    action="the announcement's energy embodied",
    props_note="announcement artefact hero-placed",
    people="solo", energy="one-to-many moment"),

# ------- community -------
"Community Cover": dict(
    setting="the community's gathering energy rendered wide across {env}",
    action="members mid-connection, belonging visible",
    props_note="community identity marks in frame",
    people="group", energy="banner-wide belonging"),
"Member Spotlight": dict(
    setting="one member celebrated centre-frame within {env}",
    action="the spotlight moment received with real emotion",
    props_note="their win's artefact in hand",
    people="solo", energy="celebration of one, felt by all"),
"Welcome Post": dict(
    setting="arrival warmth staged in {env}",
    action="the door literally or figuratively opened",
    props_note="welcome ritual props",
    people="solo", energy="first-day-belonging"),
"Group Photo": dict(
    setting="the whole group gathered in {env}",
    action="genuine mid-laughter frame",
    props_note="group identity markers",
    people="group", energy="togetherness proof"),
"Event Banner": dict(
    setting="the event experience promised in one wide frame of {env}",
    action="peak-moment energy frozen",
    props_note="event specifics given headline room",
    people="scene", energy="RSVP-driving anticipation"),
"Event Cover": dict(
    setting="the gathering staged at its most inviting",
    action="the room seconds before it fills",
    props_note="event dressing complete",
    people="none", energy="occasion gravity"),
"Welcome Sign": dict(
    setting="a designed welcome moment at the entrance of {env}",
    action="signage and staging greeting arrivals",
    props_note="name-level personalisation visible",
    people="none", energy="arrival ceremony"),
"Thank You Card": dict(
    setting="a gratitude still-life within {env}",
    action="handwritten thanks mid-signature",
    props_note="card, pen and personal token",
    people="none", energy="received-and-treasured"),

# ------- course / education -------
"Module Cover": dict(
    setting="the module's core concept staged visually within {env}",
    action="the lesson's promise rendered as a scene",
    props_note="module-numbered artefact present",
    people="none", energy="curriculum-step clarity"),
"Lesson Thumbnail": dict(
    setting="one teachable moment of {env} frozen clean",
    action="the lesson's action mid-demonstration",
    props_note="lesson tool in hand",
    people="solo", energy="click-to-learn clarity"),
"Lesson Card": dict(
    setting="a compact lesson scene in {env}",
    action="single-concept focus",
    props_note="one lesson prop only",
    people="none", energy="bite-size legibility"),
"Welcome Lesson": dict(
    setting="the course's opening moment staged warm in {env}",
    action="first-lesson greeting toward the lens",
    props_note="course roadmap visible",
    people="solo", energy="you-belong-here start"),
"Course Bundle": dict(
    setting="the full curriculum staged as a desirable collection",
    action="components arranged to show depth and order",
    props_note="every module represented physically",
    people="none", energy="stacked-value showcase"),
"Student Success": dict(
    setting="a graduate's win moment within {env}",
    action="{moment} achieved by the student, celebrated",
    props_note="the student's result artefact",
    people="pair", energy="proof-of-transformation"),
"Student Win": dict(
    setting="the student's breakthrough staged authentically",
    action="win being shared, pride visible",
    props_note="result evidence in frame",
    people="solo", energy="relatable achievement"),
"Bonus Resource": dict(
    setting="the bonus staged as a gift within {env}",
    action="extra value being unwrapped or revealed",
    props_note="bonus artefact styled desirable",
    people="none", energy="unexpected-extra delight"),
"Live Q&A": dict(
    setting="a live call moment, question queue visible",
    action="fielding the best question with visible enjoyment",
    props_note="call interface and notes in frame",
    people="solo", energy="access-to-expert immediacy"),
"Cohort Kickoff": dict(
    setting="day-one energy in {env}, everything fresh",
    action="the opening address to the new cohort",
    props_note="kickoff materials pristine",
    people="group", energy="beginning-line electricity"),
"Workshop Replay": dict(
    setting="the recorded session staged as replay-worthy",
    action="the session's best moment as freeze-frame",
    props_note="replay interface cue subtle",
    people="solo", energy="worth-rewatching promise"),

# ------- social formats -------
"Hook Frame": dict(
    setting="a bold vertical close composition inside {env}",
    action="mid-statement intensity, gesture arrested at its peak — the frame that stops the thumb",
    props_note="one bold prop maximum",
    people="solo", energy="first-3-seconds visual jolt"),
"Pattern Break": dict(
    setting="an unexpected visual twist on {env} — wrong scale, wrong place, wrong colour, deliberately",
    action="the incongruity performed deadpan",
    props_note="the pattern-breaking element unmissable",
    people="solo", energy="scroll-halting incongruity"),
"CTA Card": dict(
    setting="a clean action-focused frame of {env}",
    action="direct address to lens, gesture toward the action zone",
    props_note="clear space held for the CTA text",
    people="solo", energy="do-this-next clarity"),
"Carousel Cover": dict(
    setting="slide-one intrigue staged in {env}",
    action="the promise of the swipe embodied",
    props_note="numbered-series cue visible",
    people="solo", energy="swipe-bait done honestly"),
"Carousel Slide": dict(
    setting="mid-sequence teaching frame within {env}",
    action="one point demonstrated cleanly",
    props_note="continuity props from cover",
    people="solo", energy="momentum through the deck"),
"Carousel Closer": dict(
    setting="final-slide resolution in {env}",
    action="conclusion delivered with save-this confidence",
    props_note="summary artefact or CTA space",
    people="solo", energy="save-and-share payoff"),
"Quote Card": dict(
    setting="a texture-rich quiet frame of {env} built for typography",
    action="ambient scene holding space for the words",
    props_note="brand texture at whisper volume",
    people="none", energy="typography-first canvas"),
"Quote Graphic": dict(
    setting="a designed quote canvas with {env} texture",
    action="no subject; the words lead",
    props_note="brand accent only",
    people="none", energy="shareable wisdom frame"),
"Before/After Reveal": dict(
    setting="the transformation split-staged within {env}",
    action="both states honest, the delta undeniable",
    props_note="matching props across both halves for fairness",
    people="solo", energy="evidence-forward contrast"),
"Scroll-Stopper": dict(
    setting="{env} at its most arresting angle",
    action="peak-drama instant frozen",
    props_note="the single most striking niche prop",
    people="solo", energy="thumb-stopping impact"),
"BTS Frame": dict(
    setting="the unpolished truth of {env} mid-process",
    action="real work happening, mess honest, {moment}",
    props_note="process artefacts uncleaned",
    people="solo", energy="authenticity through imperfection"),
"Day-in-the-Life": dict(
    setting="one true hour of the day inside {env}",
    action="routine moment elevated by honest light",
    props_note="daily-ritual props in actual use",
    people="solo", energy="relatable rhythm"),
"Reaction Frame": dict(
    setting="a tight reactive close-up staged against {env}",
    action="genuine surprise/delight arrested at peak expression",
    props_note="the thing being reacted to hinted in frame",
    people="solo", energy="emotion-first virality"),
"Profile Pic": dict(
    setting="a clean head-and-shoulders against a simplified {env} hint",
    action="direct, warm, instantly-recognisable at thumbnail size",
    props_note="none — face is the brand",
    people="solo", energy="avatar-crop legibility"),
"Story Frame": dict(
    setting="a vertical in-the-moment slice of {env}",
    action="casual immediacy, shot-on-phone honesty",
    props_note="interactive-sticker space held",
    people="solo", energy="ephemeral intimacy"),

# ------- podcast / video -------
"Episode Thumbnail": dict(
    setting="the episode's premise staged visually within {env}",
    action="host expression matched to the episode's emotional promise",
    props_note="topic prop and episode number space",
    people="solo", energy="click-through honesty"),
"Episode Cover": dict(
    setting="cover-art composition of {env} with title air",
    action="host presence at podcast-tile crop",
    props_note="show-consistent visual anchors",
    people="solo", energy="feed-tile recognisability"),
"Series Banner": dict(
    setting="the series' world established wide across {env}",
    action="host in series-consistent position",
    props_note="series identity elements",
    people="solo", energy="season-scale promise"),
"Channel Trailer": dict(
    setting="the channel's whole promise in one frame of {env}",
    action="host mid-invitation to subscribe",
    props_note="best-of props montaged",
    people="solo", energy="why-subscribe distilled"),
"Tutorial Cover": dict(
    setting="the tutorial's outcome staged beside its process in {env}",
    action="mid-demonstration at the crucial step",
    props_note="tools and result both visible",
    people="solo", energy="learn-this-fast clarity"),
"Guest Episode": dict(
    setting="two-chair interview staging within {env}",
    action="host and guest mid-exchange at the good part",
    props_note="two mics, two mugs, real rapport",
    people="pair", energy="conversation-worth-hearing"),
"End Screen Card": dict(
    setting="a calm outro frame of {env} with click-zones held clear",
    action="host gesturing to the next-video spaces",
    props_note="subscribe-zone and video-zones clean",
    people="solo", energy="watch-next choreography"),
"Documentary Frame": dict(
    setting="cinematic vérité frame of {env}",
    action="unposed truth in documentary grade",
    props_note="environmental storytelling only",
    people="solo", energy="film-grade gravitas"),
"Studio Setup": dict(
    setting="the recording studio corner of {env} as gear-story",
    action="setup detail composed with pride",
    props_note="mic, lights and acoustic detail",
    people="none", energy="craft-behind-the-content"),

# ------- print / editorial -------
"Cover Story Hero": dict(
    setting="a magazine-cover composition of {env}, masthead air held",
    action="cover-subject presence, editorial gaze",
    props_note="cover-line zones respected",
    people="solo", energy="newsstand authority"),
"Feature Spread": dict(
    setting="a double-page editorial scene of {env}",
    action="feature-subject in environmental storytelling",
    props_note="spread composed with gutter awareness",
    people="solo", energy="long-read invitation"),
"Opening Spread": dict(
    setting="the article's opening image — {env} at its most evocative",
    action="scene-setting stillness before the first paragraph",
    props_note="topic props as visual thesis",
    people="solo", energy="chapter-opening breath"),
"Pull Quote": dict(
    setting="a texture field from {env} for typographic pull",
    action="ambient support for the pulled words",
    props_note="texture only",
    people="none", energy="typographic rest-stop"),
"Editor Letter": dict(
    setting="the editor's desk corner of {env}, personal and considered",
    action="mid-thought at the letter's honest line",
    props_note="draft pages and favoured pen",
    people="solo", energy="first-person trust"),
"Author Portrait": dict(
    setting="a literary portrait against the textures of {env}",
    action="author presence, thought visible",
    props_note="the work subtly present",
    people="solo", energy="dust-jacket gravitas"),
"Author Sidebar": dict(
    setting="a compact bio-portrait crop within {env}",
    action="approachable expertise at column width",
    props_note="single identifying prop",
    people="solo", energy="margin-note warmth"),
"Photo Essay": dict(
    setting="a narrative sequence frame from the world of {env}",
    action="story caught between moments",
    props_note="sequential visual threads",
    people="scene", energy="images-that-speak"),
"Section Break": dict(
    setting="a palette-cleansing abstract of {env} textures",
    action="visual rest between chapters",
    props_note="texture and light only",
    people="none", energy="editorial breathing room"),
"Magazine Header": dict(
    setting="a banner-crop editorial scene of {env}",
    action="section identity at a glance",
    props_note="header-band discipline",
    people="none", energy="masthead-adjacent polish"),
"Print Hero": dict(
    setting="print-resolution staging of {env} at full ceremony",
    action="the printed piece's promise embodied",
    props_note="print artefacts with tactile presence",
    people="solo", energy="hold-in-your-hands quality"),

# ------- events print -------
"Invitation Front": dict(
    setting="the invitation suite staged on considered texture within {env}",
    action="calligraphy or seal detail mid-perfection",
    props_note="suite pieces layered with ribbon and seal",
    people="none", energy="occasion promised on paper"),
"Save the Date": dict(
    setting="date-announcement styling within {env}",
    action="the date given ceremonial space",
    props_note="calendar-moment props",
    people="none", energy="anticipation on cardstock"),
"Menu Card": dict(
    setting="a place-setting vignette with the menu card hero",
    action="table story told through one setting",
    props_note="menu, glassware and linen dialogue",
    people="none", energy="taste promised visually"),
"Table Number": dict(
    setting="a table-number moment within the styled event scape",
    action="wayfinding made beautiful",
    props_note="number stand and florals",
    people="none", energy="detail-level hospitality"),
"Photo Booth Backdrop": dict(
    setting="the event's photo moment staged and lit",
    action="backdrop ready for the night's laughter",
    props_note="props table and backdrop dressing",
    people="none", energy="memory-machine ready"),
"Event Day Banner": dict(
    setting="event-day arrival staging at banner width",
    action="the occasion announced at scale",
    props_note="event identity at distance-legibility",
    people="none", energy="today-is-the-day"),

# ------- ecommerce / product -------
"Hero Product Shot": dict(
    setting="the product staged hero-centre in {env} light",
    action="product presence with tactile realism",
    props_note="supporting props at respectful distance",
    people="none", energy="buy-now clarity"),
"Flat Lay": dict(
    setting="a top-down composition of the offer's world on considered surface",
    action="every element placed with grid discipline",
    props_note="complete story in one plane",
    people="none", energy="overhead order"),
"Detail Crop": dict(
    setting="macro attention on the craft detail within {env}",
    action="quality visible at thread level",
    props_note="the detail that justifies the price",
    people="none", energy="craftsmanship proof"),
"Texture Close-Up": dict(
    setting="material truth of {env} at touch distance",
    action="texture as trust",
    props_note="surface and light only",
    people="none", energy="tactile desire"),
"Packaging Reveal": dict(
    setting="the unboxing moment mid-lift within {env}",
    action="hands opening with ceremony",
    props_note="packaging layers as experience",
    people="none", energy="arrival-day delight"),
"On-Model Hero": dict(
    setting="the offer worn or used by its person in {env}",
    action="product in living context",
    props_note="lifestyle congruence complete",
    people="solo", energy="see-yourself-in-it"),
"Collection Hero": dict(
    setting="the full collection arranged as family within {env}",
    action="range and coherence in one frame",
    props_note="every variant present",
    people="none", energy="depth-of-range authority"),
}

# Keyword fallback rules (checked in order) for bases without exact entries.
FALLBACK_RULES = [
    (("thumbnail","thumb"), "Lesson Thumbnail"),
    (("cover","banner","header"), "Magazine Header"),
    (("hero",), "Hero Image"),
    (("portrait","headshot","bio","avatar","profile"), "About Page Portrait"),
    (("quote",), "Quote Card"),
    (("carousel",), "Carousel Slide"),
    (("workshop","training","class","lesson","module","curriculum","tutorial"), "Workshop in Action"),
    (("welcome","onboarding"), "Welcome Hero"),
    (("celebrat","win","success","milestone","certificate","badge"), "Celebration Moment"),
    (("community","member","group","cohort","forum","hub","space","network"), "Community Cover"),
    (("testimonial","proof","trust","guarantee"), "Testimonial Backdrop"),
    (("email","newsletter","digest","broadcast","sequence"), "Email Banner"),
    (("pricing","checkout","cart","upsell","offer","bundle","sales","promo","launch","funnel"), "Sales Page Hero"),
    (("bts","behind"), "BTS Frame"),
    (("workspace","desk","setup","studio","tour"), "Workspace Image"),
    (("event","live","stage","keynote","conference"), "Live Event"),
    (("pin","board","mood"), "Flat Lay"),
    (("product","mockup","packaging","shot"), "Hero Product Shot"),
    (("resource","library","toolkit","workbook","download","preview","catalog"), "Resource Hero"),
    (("story","frame","reel","hook","stitch","duet","reaction","ugc","trend"), "Hook Frame"),
    (("cta","booking","subscribe","link"), "CTA Card"),
    (("post","feed","tweet","thread","tip"), "Scroll-Stopper"),
    (("footer","splash","icon","app"), "Social Background"),
]

def resolve_staging(base_name):
    if base_name in STAGING:
        return STAGING[base_name]
    low = base_name.lower()
    for keys, target in FALLBACK_RULES:
        if any(k in low for k in keys):
            return STAGING[target]
    return STAGING["Lifestyle Shot"]
