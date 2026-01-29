"""Script generation using templates and analyzed patterns."""

import random
from datetime import datetime
from typing import Optional

from .config import TARGET_WORD_COUNT
from .analyzer import VideoAnalyzer


class ScriptGenerator:
    """Generates Hinglish video scripts based on analyzed patterns."""

    def __init__(self):
        self.analyzer = VideoAnalyzer()

    def generate_script(
        self,
        topic: str,
        reference_videos: Optional[list] = None,
        patterns: Optional[dict] = None,
    ) -> dict:
        """
        Generate a video script for the given topic.

        Args:
            topic: The main topic for the script
            reference_videos: Optional list of successful videos to learn from
            patterns: Optional pre-analyzed patterns dict

        Returns:
            Dict with script text, word count, and metadata
        """
        if reference_videos and not patterns:
            patterns = self.analyzer.get_successful_patterns(reference_videos)

        # Determine best patterns to use
        hook_type = self._select_hook_type(patterns)
        intro_style = self._select_intro_style(patterns)
        structure = self._select_structure(patterns)

        # Generate script sections
        hook = self._generate_hook(topic, hook_type)
        intro = self._generate_intro(topic, intro_style)
        body = self._generate_body(topic, structure, patterns)
        conclusion = self._generate_conclusion(topic)
        cta = self._generate_cta()

        # Combine sections
        script_parts = [hook, intro, body, conclusion, cta]
        full_script = "\n\n".join(part for part in script_parts if part)

        word_count = len(full_script.split())

        # Generate title suggestions
        titles = self._generate_titles(topic, patterns)

        return {
            "topic": topic,
            "script": full_script,
            "word_count": word_count,
            "estimated_duration_mins": round(word_count / 150, 1),
            "title_suggestions": titles,
            "hook_type": hook_type,
            "structure": structure,
            "generated_at": datetime.now().isoformat(),
        }

    def _select_hook_type(self, patterns: Optional[dict]) -> str:
        """Select hook type based on successful patterns."""
        if patterns and "hook_types" in patterns:
            hooks = list(patterns["hook_types"].keys())
            if hooks:
                return random.choice(hooks[:3])  # Pick from top 3
        return "curiosity"

    def _select_intro_style(self, patterns: Optional[dict]) -> str:
        """Select intro style based on successful patterns."""
        if patterns and "intro_styles" in patterns:
            styles = list(patterns["intro_styles"].keys())
            if styles:
                return styles[0]  # Use most common
        return "context_setting"

    def _select_structure(self, patterns: Optional[dict]) -> str:
        """Select content structure based on successful patterns."""
        if patterns and "content_structures" in patterns:
            structures = list(patterns["content_structures"].keys())
            if structures:
                return structures[0]
        return "argumentative"

    def _generate_hook(self, topic: str, hook_type: str) -> str:
        """Generate an opening hook."""
        hooks = {
            "curiosity": [
                f"Aaj hum baat karenge ek aise topic ki jo har Indian ko jaanna chahiye - {topic}.",
                f"Kya aapne socha hai ki {topic} ka India pe kya asar padega?",
                f"{topic} - ye topic abhi bahut important ho gaya hai. Chaliye samajhte hain kyun.",
            ],
            "urgency": [
                f"Breaking news! {topic} par aayi badi khabar jo aapko jaanni chahiye.",
                f"Abhi abhi {topic} par important development aayi hai.",
                f"Dosto, {topic} par situation bahut rapidly change ho rahi hai.",
            ],
            "exclusivity": [
                f"Aaj main aapko {topic} ke baare mein kuch exclusive insights dunga.",
                f"{topic} ki inside story - jo media nahi bata rahi.",
                f"Pehli baar {topic} ka complete analysis Hindi mein.",
            ],
            "fear": [
                f"{topic} - ye India ke liye kitna bada challenge hai, aaj samjhenge.",
                f"Kya {topic} se India ko khatra hai? Poori analysis dekhiye.",
                f"{topic} ke dangerous implications jo koi nahi bata raha.",
            ],
            "pride": [
                f"{topic} mein India ki strategy kaise kaam kar rahi hai.",
                f"Dekhiye kaise India ne {topic} mein apni position strong ki.",
                f"{topic} - India ki diplomatic victory ki kahani.",
            ],
            "informational": [
                f"Aaj ka topic hai {topic}. Isse detail mein samjhte hain.",
                f"{topic} ko samajhna zaroori hai har Indian ke liye.",
                f"Chaliye {topic} par ek comprehensive analysis karte hain.",
            ],
        }

        hook_options = hooks.get(hook_type, hooks["informational"])
        return random.choice(hook_options)

    def _generate_intro(self, topic: str, intro_style: str) -> str:
        """Generate introduction section."""
        intros = {
            "greeting": f"""Namaste dosto, swagat hai aap sabka is channel par.
Aaj hum baat karenge {topic} ke baare mein.
Ye topic bahut important hai current geopolitical scenario mein.""",

            "context_setting": f"""Is video mein hum {topic} ko detail mein samjhenge.
Main aapko background context dunga, current situation explain karunga,
aur future implications discuss karunga.""",

            "question_hook": f"""Kya aapne kabhi socha ki {topic} actually mein kya hai?
Iska India ke liye kya matlab hai?
Aaj is video mein hum in sab sawaalon ke jawab dhundhenge.""",

            "news_hook": f"""Recent developments ne {topic} ko spotlight mein la diya hai.
Bahut kuch ho raha hai behind the scenes.
Aaj main aapko sab kuch bataunga.""",

            "direct": f"""{topic} par baat karna zaroori hai.
Bahut se log is topic ko samajhna chahte hain.
Chaliye shuru karte hain.""",
        }

        return intros.get(intro_style, intros["direct"])

    def _generate_body(
        self, topic: str, structure: str, patterns: Optional[dict]
    ) -> str:
        """Generate main body content."""
        if structure == "numbered_points":
            return self._generate_numbered_body(topic)
        elif structure == "chronological":
            return self._generate_chronological_body(topic)
        elif structure == "argumentative":
            return self._generate_argumentative_body(topic)
        else:
            return self._generate_narrative_body(topic)

    def _generate_numbered_body(self, topic: str) -> str:
        """Generate body with numbered points."""
        return f"""Chaliye {topic} ko point by point samajhte hain.

**Pehla Point: Background**
Sabse pehle background samajhna zaroori hai.
{topic} ki history bahut interesting hai.
[Yahan specific background details add karein]

**Doosra Point: Current Situation**
Abhi ki situation bahut dynamic hai.
Recent developments ne sab kuch badal diya.
[Yahan current events aur facts add karein]

**Teesra Point: Key Players**
Is maamle mein kaun kaun involved hai?
Different stakeholders ki apni apni interests hain.
[Yahan key players aur unki positions add karein]

**Chautha Point: India's Position**
India ka stand kya hai is maamle mein?
Humari foreign policy kaise respond kar rahi hai?
[Yahan India's official stance aur actions add karein]

**Paanchva Point: Future Implications**
Aage kya hoga? Kya possibilities hain?
Expert opinions kya kehte hain?
[Yahan predictions aur analysis add karein]"""

    def _generate_chronological_body(self, topic: str) -> str:
        """Generate body with timeline structure."""
        return f"""Ab {topic} ki timeline samajhte hain.

**Historical Context**
Is issue ki roots kahan hain?
Purane events ne aaj ki situation kaise create ki?
[Historical events add karein]

**Recent Developments**
Pichle kuch mahino/saalon mein kya hua?
Key turning points kya the?
[Recent developments detail mein add karein]

**Current Scenario**
Aaj ki date mein situation kya hai?
Latest updates kya hain?
[Current status explain karein]

**What's Next?**
Aage kya ho sakta hai?
Different scenarios kya hain?
[Future possibilities discuss karein]"""

    def _generate_argumentative_body(self, topic: str) -> str:
        """Generate body with argumentative structure."""
        return f"""Ab {topic} ke different perspectives dekhte hain.

**Ek Taraf Se Dekhein**
Kuch experts ka maanna hai ki...
Unke arguments mein dum hai kyunki...
[Ek viewpoint detail mein explain karein]

**Doosri Taraf Se Dekhein**
Lekin doosri taraf se sochein toh...
Counter-arguments bhi valid hain...
[Alternative viewpoint present karein]

**Ground Reality**
Ab ground reality kya hai?
Facts kya kehte hain?
[Factual analysis provide karein]

**Balanced View**
Dono sides ko consider karke...
Realistic assessment ye hai ki...
[Balanced conclusion present karein]

**India's Interest**
Is sab mein India ka interest kahan hai?
Humein kya approach leni chahiye?
[India-centric analysis karein]"""

    def _generate_narrative_body(self, topic: str) -> str:
        """Generate body with narrative structure."""
        return f"""Toh {topic} ki kahani kuch is tarah hai...

**Setting the Scene**
Imagine kariye ki situation kya thi...
Sab kuch normal chal raha tha jab...
[Context establish karein]

**The Turning Point**
Phir achanak situation badli...
Ye hua kyunki...
[Key events describe karein]

**The Response**
Is par reaction kya aaya?
Different parties ne kaise respond kiya?
[Responses aur reactions cover karein]

**Where We Stand Now**
Aaj hum is point par hain...
Situation evolve ho chuki hai...
[Current state summarize karein]

**What It Means**
Is sab ka matlab kya hai India ke liye?
Humein isse kya seekhna chahiye?
[Implications discuss karein]"""

    def _generate_conclusion(self, topic: str) -> str:
        """Generate conclusion section."""
        conclusions = [
            f"""Toh dosto, {topic} par humne bahut kuch discuss kiya aaj.
Main points summarize karte hain:
- [Key point 1]
- [Key point 2]
- [Key point 3]

Is topic par developments aati rahengi.
Main aapko updated rakhta rahunga.""",

            f"""Ye thi {topic} ki complete story.
Situation bahut fluid hai abhi.
Hum dekhenge aage kya hota hai.
Aap apni opinion comment mein zaroor batayein.""",

            f"""Is video mein humne {topic} ko detail mein samjha.
Umeed hai aapko ye information useful lagi hogi.
Ye topic bahut important hai India ke future ke liye.
Stay informed, stay aware.""",
        ]

        return random.choice(conclusions)

    def _generate_cta(self) -> str:
        """Generate call-to-action."""
        ctas = [
            """Agar ye video helpful lagi toh like karein aur share karein.
Subscribe karein channel ko aur bell icon dabayein
taaki aapko naye videos ki notification mile.
Comment mein batayein aap kya sochte hain is topic par.
Milte hain next video mein. Jai Hind!""",

            """Video achhi lagi toh like zaroor karein.
Subscribe kar lijiye agar abhi tak nahi kiya.
Aur haan, comment mein apne views share karein.
Next video jaldi aayegi. Tab tak ke liye, namaste!""",

            """Is topic par aur videos chahiye toh batayein.
Channel subscribe kar lijiye free hai.
Like, share, comment - ye sab karna mat bhoolna.
Milte hain jaldi. Take care!""",
        ]

        return random.choice(ctas)

    def _generate_titles(
        self, topic: str, patterns: Optional[dict]
    ) -> list:
        """Generate title suggestions."""
        titles = []

        # Question format
        titles.append(f"{topic} - India Ke Liye Kya Matlab? | Complete Analysis")

        # Urgency format
        titles.append(f"BREAKING: {topic} Par Badi Khabar | Full Report")

        # Explainer format
        titles.append(f"{topic} Explained in Hindi | Geopolitics Analysis")

        # Numbered format
        titles.append(f"5 Important Points About {topic} | Must Watch")

        # Warning format
        titles.append(f"{topic}: India Ko Savdhaan Rehna Hoga | Analysis")

        return titles
