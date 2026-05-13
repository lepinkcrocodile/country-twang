import streamlit as st
import re
import random

LEXICON = {
    "hello": ["howdy", "hey there", "well hey"],
    "hi": ["howdy", "hey there"],
    "you all": ["y'all"],
    "you guys": ["y'all"],
    "everyone": ["all y'all", "everybody"],
    "going to": ["fixin' to", "about to"],
    "about to": ["fixin' to"],
    "want to": ["wanna", "aim to"],
    "need to": ["needta", "oughta"],
    "have to": ["gotta", "have gotta"],
    "should": ["oughta", "might oughta"],
    "could": ["might could", "could maybe"],
    "maybe": ["might could", "reckon maybe"],
    "very": ["mighty", "right", "real"],
    "really": ["mighty", "right", "real"],
    "quickly": ["right quick"],
    "soon": ["directly", "before long"],
    "later": ["after while"],
    "there": ["over yonder"],
    "over there": ["over yonder"],
    "nearby": ["right over yonder"],
    "small": ["little bitty"],
    "child": ["young'un"],
    "children": ["young'uns"],
    "people": ["folks"],
    "family": ["kinfolk"],
    "friend": ["honey", "darlin'", "sugar", "pardner"],
    "angry": ["madder than a wet hen"],
    "tired": ["wore slap out", "plumb tuckered"],
    "rich": ["livin' in high cotton"],
    "poor": ["poor as Job's turkey"],
    "brave": ["got grit"],
    "arrogant": ["too big for his britches"],
    "beautiful": ["pretty as a peach"],
    "ugly": ["rough as a cob"],
    "messy": ["cattywampus"],
    "crooked": ["cattywampus"],
    "strange": ["peculiar"],
    "food": ["vittles"],
    "dinner": ["supper"],
    "soda": ["coke"],
    "shopping cart": ["buggy"],
    "bag": ["sack"],
    "bathroom": ["powder room"],
    "yes": ["yes ma'am", "yes sir", "yessir"],
    "no": ["no ma'am", "no sir", "nah"],
    "thank you": ["much obliged", "thank ya kindly"],
    "please": ["if you don't mind", "kindly"],
    "good": ["mighty fine", "right nice"],
    "great": ["mighty fine", "fine as frog hair"],
    "bad": ["no-count", "rough"],
    "problem": ["pickle", "mess", "bad piece of business"],
    "nothing": ["not a lick"],
    "anything": ["a blessed thing"],
    "everything": ["the whole kit and caboodle"],
}

IDIOMS = [
    "Ain't that the way.",
    "I reckon that's about right.",
    "That dog'll hunt.",
    "Lord willing and the creek don't rise.",
    "Can't never could.",
    "Well, butter my biscuit.",
    "Hold your horses.",
    "That ain't my first rodeo.",
    "You can bet your boots on it.",
    "That's a whole mess of trouble.",
    "We're in tall cotton now.",
    "Don't get above your raisin'.",
]

OPENERS = [
    "Well now,",
    "I reckon,",
    "Truth be told,",
    "Now listen here,",
    "If I'm tellin' it plain,",
    "Honey,",
    "Darlin',",
    "Y'all listen,"
]

CLOSERS = [
    "if you don't mind me sayin'.",
    "and that's the long and short of it.",
    "sure as Sunday mornin'.",
    "Lord willing.",
    "ain't no two ways about it.",
    "and I mean that kindly.",
    "as far as I can tell.",
]

REGIONAL_MODES = {
    "GEN-01 / GENERAL SOUTHERN": {
        "drop_g": True,
        "double_modals": True,
        "idiom_rate": 0.35,
    },
    "APP-02 / APPALACHIAN": {
        "drop_g": True,
        "double_modals": True,
        "idiom_rate": 0.45,
        "extra": {
            "home": ["homeplace"],
            "creek": ["crick"],
            "hills": ["hollers"],
            "mountain": ["ridge"],
        },
    },
    "TX-03 / TEXAS WESTERN": {
        "drop_g": True,
        "double_modals": True,
        "idiom_rate": 0.40,
        "extra": {
            "car": ["truck"],
            "drive": ["ride"],
            "land": ["spread"],
            "business": ["outfit"],
            "friend": ["pardner"],
        },
    },
    "DS-04 / DEEP SOUTH": {
        "drop_g": True,
        "double_modals": False,
        "idiom_rate": 0.55,
        "extra": {
            "hot": ["hotter'n blue blazes"],
            "cold": ["cold as a well digger's belt buckle"],
            "rain": ["frog-strangler"],
            "gossip": ["porch talk"],
        },
    },
    "CH-05 / CHURCH SUPPER": {
        "drop_g": False,
        "double_modals": False,
        "idiom_rate": 0.25,
        "extra": {
            "nice": ["right kind"],
            "help": ["lend a hand"],
            "meeting": ["gatherin'"],
            "food": ["covered dish"],
        },
    },
}

def preserve_case(original, replacement):
    if original.isupper():
        return replacement.upper()
    if original[:1].isupper():
        return replacement[:1].upper() + replacement[1:]
    return replacement

def replace_phrase(text, phrase, options):
    replacement = random.choice(options)
    pattern = r"\b" + re.escape(phrase) + r"\b"

    def repl(match):
        return preserve_case(match.group(0), replacement)

    return re.sub(pattern, repl, text, flags=re.IGNORECASE)

def apply_lexicon(text, mode):
    lexicon = dict(LEXICON)
    extras = REGIONAL_MODES[mode].get("extra", {})

    for key, val in extras.items():
        lexicon[key] = val

    for phrase in sorted(lexicon.keys(), key=len, reverse=True):
        text = replace_phrase(text, phrase, lexicon[phrase])

    return text

def apply_grammar(text, intensity, mode):
    settings = REGIONAL_MODES[mode]

    text = re.sub(r"\byou\b", "y'all" if intensity >= 2 else "ya", text, flags=re.IGNORECASE)
    text = re.sub(r"\byour\b", "yer", text, flags=re.IGNORECASE)
    text = re.sub(r"\bmy\b", "mah" if intensity >= 3 else "my", text, flags=re.IGNORECASE)

    contractions = {
        "do not": "don't",
        "does not": "don't",
        "did not": "didn't",
        "is not": "ain't",
        "are not": "ain't",
        "am not": "ain't",
        "cannot": "can't",
        "will not": "won't",
        "I am": "I'm",
        "I have": "I've",
        "we are": "we're",
        "they are": "they're",
    }

    for old, new in contractions.items():
        text = replace_phrase(text, old, [new])

    if settings.get("drop_g") and intensity >= 2:
        text = re.sub(r"ing\b", "in'", text, flags=re.IGNORECASE)

    if intensity >= 3:
        text = re.sub(r"\band\b", "an'", text, flags=re.IGNORECASE)
        text = re.sub(r"\bthem\b", "'em", text, flags=re.IGNORECASE)
        text = re.sub(r"\bfor\b", "fer", text, flags=re.IGNORECASE)
        text = re.sub(r"\bof\b", "o'", text, flags=re.IGNORECASE)

    if settings.get("double_modals") and intensity >= 2:
        text = re.sub(r"\bI might\b", "I might could", text, flags=re.IGNORECASE)
        text = re.sub(r"\bwe might\b", "we might could", text, flags=re.IGNORECASE)
        text = re.sub(r"\bthey might\b", "they might could", text, flags=re.IGNORECASE)

    return text

def add_style_wrapping(text, intensity, mode):
    settings = REGIONAL_MODES[mode]
    output = text.strip()

    if not output:
        return ""

    output = output[0].upper() + output[1:]

    if intensity >= 2:
        output = f"{random.choice(OPENERS)} {output}"

    if intensity >= 3:
        output = f"{output}, {random.choice(CLOSERS)}"

    if random.random() < settings["idiom_rate"]:
        output = f"{output} {random.choice(IDIOMS)}"

    return output

def translate(text, mode, intensity):
    text = apply_lexicon(text, mode)
    text = apply_grammar(text, intensity, mode)
    text = add_style_wrapping(text, intensity, mode)
    return text


st.set_page_config(
    page_title="Southern Translator",
    page_icon="",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #ffffff;
    color: #000000;
    font-family: Arial, Helvetica, sans-serif;
}

.block-container {
    max-width: 1180px;
    padding-top: 42px;
    padding-bottom: 42px;
}

/* hide Streamlit chrome */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

.hero {
    border-bottom: 1px solid #000;
    padding-bottom: 28px;
    margin-bottom: 32px;
}

.logo {
    font-size: 13px;
    letter-spacing: 0.22em;
    font-weight: 700;
    text-transform: uppercase;
    margin-bottom: 56px;
}

.title {
    font-size: clamp(54px, 10vw, 132px);
    line-height: 0.88;
    letter-spacing: -0.08em;
    font-weight: 900;
    text-transform: uppercase;
    margin: 0;
}

.subtitle {
    max-width: 520px;
    font-size: 14px;
    line-height: 1.45;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 24px;
}

.section-label {
    font-size: 11px;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    font-weight: 700;
    margin-bottom: 8px;
}

textarea {
    background: #ffffff !important;
    color: #000000 !important;
    border: 1px solid #000000 !important;
    border-radius: 0 !important;
    font-family: Arial, Helvetica, sans-serif !important;
    font-size: 16px !important;
    min-height: 240px !important;
}

textarea:focus {
    border: 2px solid #000000 !important;
    box-shadow: none !important;
}

.stButton > button {
    width: 100%;
    background: #000000;
    color: #ffffff;
    border: 1px solid #000000;
    border-radius: 0;
    padding: 16px 24px;
    font-size: 13px;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    font-weight: 800;
}

.stButton > button:hover {
    background: #ffffff;
    color: #000000;
    border: 1px solid #000000;
}

div[data-baseweb="select"] {
    border: 1px solid #000000 !important;
    border-radius: 0 !important;
    background: #ffffff !important;
}

.stSlider {
    padding-top: 6px;
}

.output-box {
    min-height: 240px;
    border: 1px solid #000000;
    padding: 18px;
    font-size: 20px;
    line-height: 1.35;
    font-weight: 700;
    text-transform: uppercase;
    background: #ffffff;
}

.meta-row {
    display: flex;
    justify-content: space-between;
    gap: 18px;
    border-top: 1px solid #000;
    margin-top: 32px;
    padding-top: 16px;
    font-size: 11px;
    letter-spacing: 0.14em;
    text-transform: uppercase;
}

.example-title {
    margin-top: 52px;
    border-top: 1px solid #000;
    padding-top: 18px;
    font-size: 12px;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    font-weight: 900;
}

div[data-testid="stExpander"] {
    border: 1px solid #000 !important;
    border-radius: 0 !important;
    background: white !important;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <div class="logo">SOUTHERN TRANSLATOR / DIALECT ENGINE</div>
    <h1 class="title">SOUTHERN<br>TEXT<br>SYSTEM</h1>
    <div class="subtitle">
        A minimal black-and-white local translator for Southern American English inspired phrasing,
        regional idioms, and folk speech patterns.
    </div>
</div>
""", unsafe_allow_html=True)

with st.expander("SYSTEM NOTES"):
    st.write("""
This is a local rule-based translator for creative writing and entertainment.
It uses Southern-style grammar patterns such as y'all, fixin' to, might could,
dropped -g endings, regional vocabulary, and idiomatic sayings.
""")

col_a, col_b = st.columns([1, 1])

with col_a:
    st.markdown('<div class="section-label">Dialect Preset</div>', unsafe_allow_html=True)
    mode = st.selectbox(
        "Dialect Preset",
        list(REGIONAL_MODES.keys()),
        label_visibility="collapsed"
    )

with col_b:
    st.markdown('<div class="section-label">Intensity</div>', unsafe_allow_html=True)
    intensity = st.slider(
        "Intensity",
        1,
        3,
        2,
        label_visibility="collapsed"
    )

left, right = st.columns([1, 1])

with left:
    st.markdown('<div class="section-label">Input / Plain English</div>', unsafe_allow_html=True)
    input_text = st.text_area(
        "Input",
        value="I am going to ask everyone if they want to come over later because we have a very important family dinner.",
        label_visibility="collapsed",
        height=260
    )

with right:
    st.markdown('<div class="section-label">Output / Southern Translation</div>', unsafe_allow_html=True)

    if "last_result" not in st.session_state:
        st.session_state.last_result = ""

    st.markdown(
        f'<div class="output-box">{st.session_state.last_result or "TRANSLATION OUTPUT WILL APPEAR HERE."}</div>',
        unsafe_allow_html=True
    )

if st.button("Translate"):
    st.session_state.last_result = translate(input_text, mode, intensity)
    st.rerun()

st.markdown(f"""
<div class="meta-row">
    <div>Preset: {mode}</div>
    <div>Intensity: {intensity}</div>
    <div>Localhost Build</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="example-title">Example Inputs</div>', unsafe_allow_html=True)

examples = [
    "You all should come over soon because dinner is almost ready.",
    "I am very tired and I need to go home quickly.",
    "Maybe we could help your friend with that problem.",
    "The children are playing near the river over there.",
    "That arrogant man thinks he is better than everyone.",
]

for example in examples:
    if st.button(example):
        st.session_state.last_result = translate(example, mode, intensity)
        st.rerun()