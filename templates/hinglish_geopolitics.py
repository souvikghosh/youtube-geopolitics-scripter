"""Hinglish geopolitics script templates."""

# Opening hooks for different scenarios
HOOKS = {
    "india_china": [
        "India-China border par phir se tension badh gayi hai. Aaj samjhenge puri situation.",
        "LAC par kya chal raha hai? Chinese activities suspicious hain. Dekhiye full report.",
        "Dragon phir se aggressive ho gaya hai. India ka response kya hoga?",
    ],
    "india_pakistan": [
        "Pakistan ne phir se cross-border action liya hai. India ki response ready hai.",
        "LOC par tensions high hain. Aaj ki badi khabar dekhiye.",
        "Pakistan ki nai strategy kya hai? India ke liye implications kya hain?",
    ],
    "diplomatic": [
        "International level par India ki position aur strong ho rahi hai.",
        "Diplomatic circles mein badi movement hai. India ka role key hai.",
        "Global stage par India kaise apni jagah bana raha hai? Analysis dekhiye.",
    ],
    "defense": [
        "India ki military capability aur strong ho rahi hai. New developments dekhiye.",
        "Defense sector mein bada announcement aaya hai. Full details aaj.",
        "Indian Armed Forces ki strength badh rahi hai. Strategic importance samjhiye.",
    ],
    "general": [
        "Aaj ka topic bahut important hai India ke future ke liye.",
        "Ye development bahut significant hai. Samjhna zaroori hai.",
        "Chaliye aaj ek important geopolitical issue discuss karte hain.",
    ],
}

# Intro templates
INTROS = {
    "formal": """Namaste dosto, swagat hai aap sabka.
Aaj hum baat karenge {topic} ke baare mein.
Ye video end tak dekhiyega, bahut important information hai.""",

    "casual": """Kya haal hai dosto? Umeed hai sab badhiya honge.
Aaj ka topic hai {topic}.
Interesting hai, stay tuned.""",

    "urgent": """Dosto bahut zaroori video hai ye.
{topic} par badi khabar aayi hai.
Dhyan se suniyega.""",

    "educational": """Aaj hum samjhenge {topic} ko.
Background se lekar current situation tak - sab cover karenge.
Toh chaliye shuru karte hain.""",
}

# Body section templates
BODY_SECTIONS = {
    "background": """**Background Samjhiye**

{topic} ko samajhne ke liye pehle background jaanna zaroori hai.

Is issue ki history {year} se shuru hoti hai.
Tab {historical_context} hua tha.

Uske baad se situation evolve hoti rahi.
Key events the:
- {event_1}
- {event_2}
- {event_3}

Ye background samajhna important hai kyunki aaj ki situation isi se connected hai.""",

    "current_situation": """**Aaj Ki Situation**

Ab current scenario dekhte hain.

Abhi ki situation ye hai ki {current_status}.

Recent developments:
1. {development_1}
2. {development_2}
3. {development_3}

Ye sab bahut rapidly ho raha hai.
Har din nai khabar aa rahi hai.""",

    "india_perspective": """**India Ka Nazariya**

India is maamle ko kaise dekh raha hai?

Official stance ye hai ki {official_stance}.

MEA ne kaha hai ki {mea_statement}.

India ki strategy hai ki {strategy}.

Ye approach samajh mein aati hai kyunki {reasoning}.""",

    "international_view": """**International Community Ka Response**

Duniya kya keh rahi hai is baare mein?

America ka stand hai ki {us_stance}.
China obviously {china_stance}.
Russia ne kaha ki {russia_stance}.

UN level par {un_response}.

Overall international opinion {overall_opinion}.""",

    "implications": """**India Ke Liye Kya Matlab Hai?**

Is sab ka India par kya asar padega?

Short-term mein:
- {short_term_1}
- {short_term_2}

Long-term implications:
- {long_term_1}
- {long_term_2}

Strategic perspective se {strategic_impact}.

Economic impact bhi hoga - {economic_impact}.""",

    "expert_opinions": """**Experts Kya Kehte Hain?**

Maine kai experts se baat ki aur research kiya.

Defense experts ka maanna hai ki {defense_expert}.

Former diplomats kehte hain ki {diplomat_view}.

Strategic analysts ke according {analyst_view}.

Overall consensus ye hai ki {consensus}.""",

    "comparison": """**Comparison Karte Hain**

{option_1} vs {option_2} - kya better hai India ke liye?

{option_1} ke pros:
- {pro_1}
- {pro_2}

{option_1} ke cons:
- {con_1}
- {con_2}

{option_2} ki baat karein toh {option_2_analysis}.

Overall, {comparison_conclusion}.""",
}

# Conclusion templates
CONCLUSIONS = {
    "summary": """**Conclusion**

Toh dosto, aaj humne {topic} par bahut kuch discuss kiya.

Key takeaways:
1. {takeaway_1}
2. {takeaway_2}
3. {takeaway_3}

Situation developing hai.
Main aapko updates deta rahunga.

Aap apni opinion comment mein zaroor share karein.""",

    "call_to_action": """**Aage Kya?**

Is topic par aur bhi developments aayengi.

Aap kya kar sakte hain:
- Informed rahiye
- Credible sources follow kariye
- Fake news se bachiye

Channel subscribe kar lijiye taaki next update miss na ho.
Jai Hind!""",

    "thought_provoking": """**Sochne Ki Baat**

Ye situation simple nahi hai.

{thought_1}
{thought_2}

Aapko kya lagta hai? Comment mein batayein.

India ka future bright hai, bas awareness zaroori hai.
Milte hain next video mein.""",
}

# CTA templates
CTAS = {
    "standard": """Video achhi lagi toh LIKE zaroor karein.
Channel SUBSCRIBE kar lijiye agar nahi kiya.
BELL ICON dabana mat bhoolna for notifications.
SHARE karein apne friends ke saath.
COMMENT mein apna opinion dein.
Milte hain next video mein. Namaste!""",

    "short": """Like, Share, Subscribe!
Comment mein batao kya lagta hai.
Next video jaldi. Jai Hind!""",

    "engagement": """Ek minute rukiye!
Subscribe karne ke baad comment zaroor karein.
Batayein aur konsa topic cover karun?
Aapka feedback bahut important hai.
Thank you for watching!""",
}

# Transition phrases
TRANSITIONS = [
    "Ab agle point par chalte hain...",
    "Iske alawa ek aur important baat...",
    "Ye toh hui ek side, ab doosri side dekhte hain...",
    "Is context mein ye samajhna zaroori hai ki...",
    "Ab current situation ki baat karte hain...",
    "Lekin ek minute, ye bhi samajhiye...",
    "Interesting baat ye hai ki...",
    "Yahan pe ek twist hai...",
    "Ab asli sawaal ye hai ki...",
    "Is par thoda detail mein jaate hain...",
]

# Emphasis phrases
EMPHASIS = [
    "Ye bahut important point hai...",
    "Dhyan se suniye...",
    "Ye samajhna zaroori hai...",
    "Bhoolna mat ye baat...",
    "Key point ye hai ki...",
    "Sabse important baat...",
    "Yaad rakhiye...",
    "Critical point hai ye...",
]

# Common Hinglish phrases for geopolitics content
HINGLISH_PHRASES = {
    "agreement": "is baat se agree karna hoga ki",
    "however": "lekin saath hi saath ye bhi sochiye",
    "therefore": "isliye ye clear hai ki",
    "because": "kyunki ground reality ye hai ki",
    "in_conclusion": "final conclusion ye hai ki",
    "experts_say": "experts ke according",
    "reportedly": "reports ke mutabik",
    "allegedly": "allegedly aisa kaha ja raha hai ki",
    "officially": "officially jo statement aayi hai",
    "unofficially": "unofficially sources keh rahe hain ki",
}


def get_hook(category: str = "general") -> str:
    """Get a random hook for the given category."""
    import random
    hooks = HOOKS.get(category, HOOKS["general"])
    return random.choice(hooks)


def get_intro(style: str, topic: str) -> str:
    """Get an intro for the given style and topic."""
    template = INTROS.get(style, INTROS["formal"])
    return template.format(topic=topic)


def get_conclusion(style: str, **kwargs) -> str:
    """Get a conclusion with the given style and parameters."""
    template = CONCLUSIONS.get(style, CONCLUSIONS["summary"])
    return template.format(**kwargs)


def get_cta(style: str = "standard") -> str:
    """Get a call-to-action."""
    return CTAS.get(style, CTAS["standard"])


def get_transition() -> str:
    """Get a random transition phrase."""
    import random
    return random.choice(TRANSITIONS)


def get_emphasis() -> str:
    """Get a random emphasis phrase."""
    import random
    return random.choice(EMPHASIS)
