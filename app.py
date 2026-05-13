import streamlit as st
import re
import random
import html
from datetime import datetime

# =========================================================
# SOUTHERN TEXT SYSTEM
# Deep rule-based Southern American English style translator.
# Local / Streamlit Cloud ready.
# =========================================================

# -------------------------
# CORE LEXICON
# -------------------------

LEXICON = {
    "hello": ["howdy", "hey there", "well hey", "hey y'all"],
    "hi": ["howdy", "hey there", "hey now"],
    "you all": ["y'all", "all y'all"],
    "you guys": ["y'all", "all y'all"],
    "everyone": ["all y'all", "everybody", "all them folks"],
    "everybody": ["all y'all", "everybody"],
    "going to": ["fixin' to", "about to", "aimin' to"],
    "about to": ["fixin' to"],
    "want to": ["wanna", "aim to", "got a mind to"],
    "need to": ["needta", "oughta", "gotta"],
    "have to": ["gotta", "have gotta", "gotta up and"],
    "should": ["oughta", "might oughta"],
    "could": ["might could", "could maybe"],
    "maybe": ["might could", "reckon maybe", "like as not"],
    "very": ["mighty", "right", "real", "plumb"],
    "really": ["mighty", "right", "real", "sure enough"],
    "quickly": ["right quick", "in a hurry", "quicker'n a hiccup"],
    "soon": ["directly", "before long", "here directly"],
    "later": ["after while", "directly", "by and by"],
    "there": ["over yonder"],
    "over there": ["over yonder", "right over yonder"],
    "nearby": ["right over yonder", "not far off"],
    "small": ["little bitty", "itty-bitty"],
    "large": ["big ol'", "great big"],
    "child": ["young'un", "little one"],
    "children": ["young'uns", "little ones"],
    "people": ["folks", "peoplefolk"],
    "family": ["kinfolk", "my people"],
    "friend": ["honey", "darlin'", "sugar", "pardner", "old friend"],
    "enemy": ["varmint", "no-count fella"],
    "angry": ["madder than a wet hen", "fit to be tied", "spittin' nails"],
    "tired": ["wore slap out", "plumb tuckered", "bone tired"],
    "rich": ["livin' in high cotton", "high on the hog"],
    "poor": ["poor as Job's turkey", "barely makin' do"],
    "brave": ["got grit", "stout-hearted"],
    "arrogant": ["too big for his britches", "all hat and no cattle"],
    "beautiful": ["pretty as a peach", "fair as spring"],
    "ugly": ["rough as a cob", "uglier than homemade sin"],
    "messy": ["cattywampus", "all tore up"],
    "crooked": ["cattywampus", "crooked as a dog's hind leg"],
    "strange": ["peculiar", "odd as a three-dollar bill"],
    "food": ["vittles", "supper fixin's"],
    "dinner": ["supper"],
    "soda": ["coke"],
    "shopping cart": ["buggy"],
    "bag": ["sack"],
    "bathroom": ["powder room", "washroom"],
    "yes": ["yes ma'am", "yes sir", "yessir", "sure enough"],
    "no": ["no ma'am", "no sir", "nah", "not hardly"],
    "thank you": ["much obliged", "thank ya kindly", "I appreciate ya"],
    "please": ["if you don't mind", "kindly"],
    "good": ["mighty fine", "right nice", "decent"],
    "great": ["mighty fine", "fine as frog hair", "real good"],
    "bad": ["no-count", "rough", "sorry"],
    "problem": ["pickle", "mess", "bad piece of business"],
    "nothing": ["not a lick", "not a blessed thing"],
    "anything": ["a blessed thing", "anything at all"],
    "everything": ["the whole kit and caboodle", "all of it"],
    "house": ["homeplace", "place"],
    "home": ["homeplace", "the house"],
    "road": ["blacktop", "roadway"],
    "car": ["truck", "ride"],
    "drive": ["ride", "haul"],
    "work": ["put in a day", "work"],
    "meeting": ["gatherin'", "sit-down"],
    "money": ["cash money", "pocket change"],
    "police": ["the law", "sheriff"],
    "woman": ["lady", "gal"],
    "man": ["fella", "old boy"],
    "boy": ["young fella", "boy"],
    "girl": ["gal", "young lady"],
    "water": ["well water", "water"],
    "coffee": ["coffee", "a cup"],
    "rain": ["rain", "frog-strangler"],
    "hot": ["hotter'n blue blazes", "powerful hot"],
    "cold": ["cold as creek water", "right cold"],
}

# -------------------------
# 100 IDIOMS
# -------------------------

IDIOMS = [
    "That dog'll hunt.",
    "Lord willing and the creek don't rise.",
    "Ain't that the truth.",
    "You can bet your boots on it.",
    "That ain't my first rodeo.",
    "Well butter my biscuit.",
    "Don't get above your raisin'.",
    "Hold your horses.",
    "Can't never could.",
    "We're in tall cotton now.",
    "Like tryin' to nail Jell-O to a tree.",
    "Busier than a one-legged man at a butt-kickin' contest.",
    "Fine as frog hair split four ways.",
    "Madder than a wet hen.",
    "Crooked as a dog's hind leg.",
    "Hotter than blue blazes.",
    "Drunker than Cooter Brown.",
    "Tighter than bark on a tree.",
    "Ugly as homemade sin.",
    "Slicker than owl grease.",
    "That boy couldn't pour water out a boot.",
    "Nervous as a long-tail cat in a room full of rockin' chairs.",
    "Like pullin' teeth from a mule.",
    "Bless your little heart.",
    "She acts uglier than a sprayed roach.",
    "That'll learn ya.",
    "Like herdin' cats.",
    "Like a duck on a June bug.",
    "Like white on rice.",
    "Like stink on a mule.",
    "A few fries short of a Happy Meal.",
    "Not enough room to cuss a cat.",
    "Fixin' to raise Cain.",
    "Happy as a dead pig in the sunshine.",
    "That rooster won't crow.",
    "He's all hat and no cattle.",
    "She could talk the bark off a pine tree.",
    "Tougher than a two-dollar steak.",
    "Cold as a well digger's belt buckle.",
    "If brains was leather, he couldn't saddle a junebug.",
    "Like molasses in January.",
    "That don't amount to a hill of beans.",
    "Bless his pea-pickin' heart.",
    "Runnin' around like a chicken with its head cut off.",
    "Scarce as hen's teeth.",
    "Like puttin' lipstick on a hog.",
    "Full as a tick.",
    "Like a possum up a gum tree.",
    "Like tryin' to baptize a cat.",
    "That fella's wound tighter than a banjo string.",
    "That cow's already left the barn.",
    "Too poor to paint and too proud to whitewash.",
    "That ain't worth a plugged nickel.",
    "She's sweeter than tea in July.",
    "That boy's got more excuses than Carter's got liver pills.",
    "Like throwin' rocks at the moon.",
    "Rode hard and put away wet.",
    "Like dancin' with the devil in church shoes.",
    "Couldn't hit water if he fell out a boat.",
    "He's got a hitch in his get-along.",
    "That train already left the station.",
    "Like a mule starin' at a new gate.",
    "Dumber than a sack of hammers.",
    "Like two cats in a feed sack.",
    "Like carryin' coals to Newcastle.",
    "Like throwin' good money after bad.",
    "That ain't worth the powder to blow it to hell.",
    "Sweatin' like a sinner in church.",
    "Quiet as church mice.",
    "Like tryin' to milk a bull.",
    "Like teachin' a hog to sing.",
    "Hardheaded as a billy goat.",
    "That'll put hair on your chest.",
    "Like a frog in a hailstorm.",
    "Like ridin' a blind mule backwards.",
    "That ain't fit for man nor beast.",
    "That boy's slicker than creek mud.",
    "Like fishin' in a mud puddle.",
    "That went over like a fart in church.",
    "Like a tornado in a trailer park.",
    "Like syrup slidin' downhill.",
    "Like huntin' bear with a switch.",
    "Like tryin' to saddle a fish.",
    "That ol' gal's meaner than a striped snake.",
    "Like a June bug on a screen door.",
    "That fella ain't wrapped too tight.",
    "Like watchin' paint dry on a rainy day.",
    "Like chickens comin' home to roost.",
    "Like a mule kickin' downhill.",
    "Like thunder before rain.",
    "Like tryin' to stop the wind with a fence post.",
    "Like carryin' a greased pig uphill.",
    "Like a possum playin' dead.",
    "Like an old hound on a porch.",
    "That don't sit right with me.",
    "Like corn through a goose.",
    "Like tryin' to plow concrete.",
    "Like a fox in a henhouse.",
    "Like mud on Sunday shoes.",
    "Like a preacher at a barbecue.",
    "Like rain on a tin roof.",
]

# -------------------------
# 100 SENTENCE ENDINGS
# -------------------------

SENTENCE_ENDINGS = [
    "if that makes a lick o' sense.",
    "Lord willin'.",
    "I reckon.",
    "ain't no denyin' it.",
    "sure as shootin'.",
    "as my granddaddy used to say.",
    "and that's gospel truth.",
    "mark my words.",
    "bless your soul.",
    "you hear me?",
    "far as I can tell.",
    "if the creek don't rise.",
    "plain as day.",
    "you best believe.",
    "I ain't kiddin'.",
    "that's just the way of it.",
    "ain't no two ways around it.",
    "same as always.",
    "like a mule in mud.",
    "if you catch my drift.",
    "and I mean that kindly.",
    "if I'm bein' honest.",
    "Lord have mercy.",
    "that's the long and short of it.",
    "truth be told.",
    "if I know my people.",
    "if memory serves.",
    "and that ain't nothin' new.",
    "same song, second verse.",
    "if you ask me.",
    "and that's all she wrote.",
    "whether folks like it or not.",
    "come hell or high water.",
    "rain or shine.",
    "you know how it goes.",
    "same as Sunday supper.",
    "bless his heart.",
    "bless her heart.",
    "you can write that down.",
    "Lord knows.",
    "like I've always said.",
    "ain't that somethin'.",
    "if that don't beat all.",
    "you ain't wrong.",
    "like clockwork.",
    "by and by.",
    "one way or another.",
    "same as ever.",
    "sure enough.",
    "whether you like it or not.",
    "as sure as I'm sittin' here.",
    "as sure as sunrise.",
    "as the crow flies.",
    "if the Lord sees fit.",
    "if I had to say.",
    "and I won't take it back.",
    "as plain as a fence post.",
    "and that's a fact.",
    "take it or leave it.",
    "if the good Lord allows.",
    "and don't you forget it.",
    "if that don't tell the tale.",
    "and there it is.",
    "like it or lump it.",
    "for all the world to see.",
    "till kingdom come.",
    "if I ever saw it.",
    "and I know that much.",
    "as sure as biscuits need gravy.",
    "and that's no lie.",
    "if I can help it.",
    "whether it suits anybody or not.",
    "and that settles it.",
    "in this neck of the woods.",
    "from here to Sunday.",
    "with bells on.",
    "if you know what I mean.",
    "and that's the size of it.",
    "till the cows come home.",
    "if it takes all day.",
    "and then some.",
    "as good as gold.",
    "no harm meant.",
    "no offense taken.",
    "if you'll pardon me.",
    "with all due respect.",
    "as my mama would say.",
    "as my daddy told it.",
    "and I got receipts.",
    "no need to dress it up.",
    "as honest as I can be.",
    "before God and everybody.",
    "as true as rain.",
    "and that's how the biscuit crumbles.",
    "like Sunday after church.",
    "as steady as an old porch swing.",
    "if I don't miss my guess.",
    "when all's said and done.",
    "and that's the heart of it.",
    "simple as that.",
]

# -------------------------
# 100 PORCH FILLERS / DISCOURSE MARKERS
# -------------------------

PORCH_FILLERS = [
    "Well now",
    "Shoot",
    "Mercy",
    "Good Lord",
    "I swear",
    "Listen here",
    "Honey",
    "Darlin'",
    "Lord have mercy",
    "You know",
    "Reckon",
    "Ain't it funny how",
    "I'll tell ya what",
    "Now hold on",
    "Would ya look at that",
    "Well sir",
    "Now see here",
    "I'll be",
    "Good gracious",
    "Well bless my soul",
    "I declare",
    "By God",
    "Lordy",
    "You just wait",
    "Funny thing is",
    "As sure as rain",
    "Truth is",
    "I mean honestly",
    "Can I tell ya somethin'",
    "Lemme tell ya",
    "Back in my day",
    "Now don't get me wrong",
    "One thing about it",
    "Far as I know",
    "Ain't that somethin'",
    "Now honey",
    "Look here",
    "Well butter my biscuit",
    "If I'm tellin' it straight",
    "Well I'll be damned",
    "No sir",
    "No ma'am",
    "Yessir",
    "You know what",
    "Hear me out",
    "Now I ain't one to gossip",
    "I tell ya",
    "Truth be told",
    "Wouldn't ya know it",
    "Well ain't that somethin'",
    "Bless it",
    "Goodness gracious",
    "My lands",
    "Lawsy",
    "Hush now",
    "Don't that beat all",
    "If it ain't the truth",
    "I'm just sayin'",
    "Between you and me",
    "Now wait just a minute",
    "Ain't no use pretendin'",
    "Don't go rushin' me",
    "I'll say this much",
    "To be fair",
    "As I live and breathe",
    "Well I never",
    "I do declare",
    "Lord knows",
    "Now as for me",
    "You best believe",
    "I ain't lyin'",
    "No foolin'",
    "Cross my heart",
    "If we're bein' plain",
    "If we're speakin' honestly",
    "That reminds me",
    "Come to think of it",
    "On the other hand",
    "As luck would have it",
    "Wouldn't you figure",
    "Wouldn't that just be it",
    "Now that there",
    "Say what you will",
    "I'm of a mind",
    "I got half a notion",
    "Don't make me laugh",
    "Bless your bones",
    "Well hush my mouth",
    "For what it's worth",
    "I ain't sayin' much",
    "I'm only tellin' you",
    "You didn't hear it from me",
    "If the shoe fits",
    "Mind you",
    "Mark me",
    "I'll tell it true",
    "Let me put it this way",
    "I don't mean no harm",
    "I ain't tryin' to fuss",
    "Well there you go",
]

# -------------------------
# 100 SOUTHERN SIMILES
# -------------------------

SOUTHERN_SIMILES = [
    "hotter than blue blazes",
    "nervous as a long-tail cat in a room full of rockin' chairs",
    "happier than a dead pig in the sunshine",
    "crooked as a dog's hind leg",
    "busier than a one-legged man at a butt-kickin' contest",
    "slicker than owl grease",
    "slower than molasses in January",
    "finer than frog hair split four ways",
    "madder than a wet hen",
    "uglier than homemade sin",
    "meaner than a snake",
    "quiet as church mice",
    "drunker than Cooter Brown",
    "tighter than bark on a tree",
    "hardheaded as a billy goat",
    "sweatin' like a sinner in church",
    "poor as Job's turkey",
    "blind as a bat",
    "happy as a clam at high tide",
    "mean as a junkyard dog",
    "stubborn as a mule",
    "busy as bees in August",
    "cold as creek water in January",
    "slow as syrup downhill",
    "fast as greased lightning",
    "wilder than a March hare",
    "rough as a cob",
    "crooked as river roots",
    "dark as a coal pit",
    "bright as noon sun",
    "sweet as tea in July",
    "loud as a rooster at daybreak",
    "thin as a fence rail",
    "big as all outdoors",
    "clean as a hound's tooth",
    "sharp as a briar",
    "dull as dishwater",
    "dry as a popcorn fart",
    "wet as a drowned rat",
    "mad as a hornet",
    "proud as a peacock",
    "pretty as a picture",
    "soft as biscuit dough",
    "hard as a pine knot",
    "flat as a flitter",
    "lost as last year's Easter egg",
    "hungry as a wolf",
    "full as a tick",
    "lazy as a porch dog",
    "jumpy as a frog on a hot skillet",
    "quick as a wink",
    "slow as Christmas comin'",
    "smooth as butter",
    "rough as sawmill lumber",
    "sharp as a tack",
    "sore as a boil",
    "sweet as molasses",
    "sour as green persimmons",
    "tight as a tick",
    "loose as a goose",
    "wild as a buck",
    "tender as a mother's prayer",
    "lonesome as a train whistle",
    "dark as the inside of a cow",
    "bright as a new penny",
    "skittish as a colt",
    "calm as pond water",
    "quiet as a graveyard",
    "noisy as a henhouse",
    "mean as a stepped-on rattler",
    "bold as brass",
    "scared as a rabbit in a dog pen",
    "happy as a possum in persimmons",
    "cold as a witch's pantry",
    "hot as a depot stove",
    "tough as boot leather",
    "weak as dishwater",
    "old as the hills",
    "fresh as spring rain",
    "poor as dirt",
    "rich as cream",
    "slick as wet clay",
    "stuck as a wagon in mud",
    "straight as a plumb line",
    "crooked as a mountain road",
    "clean as Sunday linen",
    "dirty as a coal shovel",
    "hungry as a field hand",
    "sleepy as a hound after huntin'",
    "wound up as an eight-day clock",
    "loose as a screen door",
    "thin as onion skin",
    "thick as thieves",
    "tall as a pine",
    "short as a stump",
    "dry as a preacher's joke",
    "soft as Spanish moss",
    "sharp as a rooster spur",
    "bitter as burnt coffee",
    "sweet as a hymn on Sunday",
]

# -------------------------
# 50 STORYTELLER PHRASES
# -------------------------

STORYTELLER_PHRASES = [
    "Now I ain't sayin' it's right, but",
    "Back where I come from,",
    "Round these parts,",
    "My people always said",
    "You learn a thing or two livin' out here.",
    "Truth is,",
    "Funny thing is,",
    "Long about sundown,",
    "One thing led to another,",
    "Next thing you know,",
    "I remember one time,",
    "Back in the old days,",
    "My granddaddy used to say,",
    "Folks around here know",
    "If there's one thing I've learned,",
    "A long time ago,",
    "Years back,",
    "One summer evenin',",
    "There was this old man once",
    "As the story goes,",
    "I heard tell of a fella who",
    "Down by the river,",
    "Out past the county line,",
    "When I was knee-high to a grasshopper,",
    "Some folks still remember",
    "Come harvest time,",
    "It was hotter'n blue blazes when",
    "The way Mama told it,",
    "Daddy never did believe it, but",
    "If you drive past the old church,",
    "Long before the highway came through,",
    "Back when folks still sat on porches,",
    "There used to be a woman who",
    "Now the sheriff knew better, but",
    "Every family has one story, and",
    "The first thing you gotta understand is",
    "Nobody wanted to say it out loud, but",
    "If the walls in that house could talk,",
    "The night it happened,",
    "By the time the rooster crowed,",
    "It started with a look,",
    "I won't swear to every word, but",
    "The old folks tell it different,",
    "My cousin swore up and down that",
    "There ain't no map for this, but",
    "If you ever been down that road,",
    "The preacher said not to mention it, but",
    "What happened next was pure foolishness:",
    "Now here's where it gets peculiar:",
    "And that brings me to this:",
]

# -------------------------
# EMOTIONAL SEMANTIC SYSTEM
# -------------------------

EMOTIONAL_EXPRESSIONS = {
    "happy": [
        "grinnin' like a possum eatin' sweet taters",
        "happy as Sunday supper",
        "livin' high on the hog",
        "pleased as punch",
        "tickled pink",
    ],
    "sad": [
        "low as a snake's belly",
        "heartbroke clean through",
        "feelin' poorly",
        "down in the mouth",
        "blue as a rain cloud",
    ],
    "angry": [
        "madder than a hornet",
        "fit to be tied",
        "spittin' nails",
        "hot under the collar",
        "mad enough to chew nails",
    ],
    "fearful": [
        "scared as a rabbit in a dog pen",
        "shakin' like a leaf",
        "nervous as a cat in a room full of rockers",
        "spooked clean through",
    ],
    "confident": [
        "steady as a fence post",
        "walkin' tall",
        "sure as sunrise",
        "full of grit",
    ],
    "lonely": [
        "lonesome as a train whistle",
        "alone as a pine on a hill",
        "empty as a church on Monday",
    ],
    "romantic": [
        "sweet on somebody",
        "moon-eyed",
        "carrying a torch",
        "soft as a porch light at dusk",
    ],
    "suspicious": [
        "smellin' a rat",
        "watchin' like a hawk",
        "not buyin' it for a minute",
        "side-eyein' the whole thing",
    ],
    "tired": [
        "wore slap out",
        "bone tired",
        "draggin' like an old hound",
        "tuckered past talkin'",
    ],
    "drunk": [
        "three sheets to the wind",
        "whiskey-bent",
        "lit up like a county fair",
        "drunker than Cooter Brown",
    ],
    "heartbroken": [
        "heartbroke clean through",
        "split down the middle",
        "cryin' into the dishwater",
    ],
    "working_class": [
        "hands rough from the day",
        "earned every dollar twice",
        "workin' sunup to sundown",
        "sweatin' for supper",
    ],
    "frontier": [
        "dust on the boots",
        "trail-worn",
        "riding against the wind",
        "hard as open country",
    ],
    "church_lady": [
        "sayin' it with casserole kindness",
        "smilin' through the judgment",
        "sweet as hymnals and side-eye",
    ],
    "outlaw": [
        "law-dodgin'",
        "mean-eyed and restless",
        "runnin' hot past midnight",
    ],
}

EMOTION_KEYWORDS = {
    "happy": ["happy", "glad", "joy", "excited", "delighted", "smile", "smiling", "laugh", "laughing"],
    "sad": ["sad", "cry", "crying", "depressed", "down", "grief", "sorry", "upset"],
    "angry": ["angry", "mad", "furious", "rage", "annoyed", "hate"],
    "fearful": ["afraid", "scared", "fear", "worried", "anxious", "nervous"],
    "confident": ["confident", "sure", "brave", "strong", "ready"],
    "lonely": ["lonely", "alone", "isolated", "forgotten"],
    "romantic": ["love", "romance", "kiss", "date", "marry", "married"],
    "suspicious": ["suspicious", "doubt", "weird", "strange", "lie", "secret"],
    "tired": ["tired", "exhausted", "sleepy", "drained"],
    "drunk": ["drunk", "drink", "whiskey", "beer", "bar"],
    "heartbroken": ["heartbroken", "breakup", "miss", "lost love"],
    "working_class": ["work", "job", "shift", "factory", "labor", "bills"],
    "frontier": ["road", "horse", "land", "town", "sheriff", "desert", "trail"],
    "church_lady": ["church", "prayer", "pray", "supper", "casserole"],
    "outlaw": ["police", "law", "run", "escape", "fight"],
}

# -------------------------
# REGIONAL MODES
# -------------------------

REGIONAL_MODES = {
    "GEN-01 / GENERAL SOUTHERN": {
        "drop_g": True,
        "double_modals": True,
        "idiom_rate": 0.35,
        "ending_rate": 0.55,
        "filler_rate": 0.40,
        "story_rate": 0.15,
        "simile_rate": 0.15,
    },
    "APP-02 / APPALACHIAN": {
        "drop_g": True,
        "double_modals": True,
        "idiom_rate": 0.45,
        "ending_rate": 0.65,
        "filler_rate": 0.45,
        "story_rate": 0.30,
        "simile_rate": 0.25,
        "extra": {
            "home": ["homeplace"],
            "creek": ["crick"],
            "hills": ["hollers"],
            "mountain": ["ridge"],
            "valley": ["holler"],
        },
    },
    "TX-03 / TEXAS WESTERN": {
        "drop_g": True,
        "double_modals": True,
        "idiom_rate": 0.40,
        "ending_rate": 0.55,
        "filler_rate": 0.35,
        "story_rate": 0.20,
        "simile_rate": 0.20,
        "extra": {
            "car": ["truck"],
            "drive": ["ride"],
            "land": ["spread"],
            "business": ["outfit"],
            "friend": ["pardner"],
            "police": ["sheriff"],
        },
    },
    "DS-04 / DEEP SOUTH PORCH": {
        "drop_g": True,
        "double_modals": False,
        "idiom_rate": 0.60,
        "ending_rate": 0.80,
        "filler_rate": 0.70,
        "story_rate": 0.35,
        "simile_rate": 0.30,
        "extra": {
            "hot": ["hotter'n blue blazes"],
            "cold": ["cold as a well digger's belt buckle"],
            "rain": ["frog-strangler"],
            "gossip": ["porch talk"],
            "nice": ["sweet as tea"],
        },
    },
    "CH-05 / CHURCH SUPPER": {
        "drop_g": False,
        "double_modals": False,
        "idiom_rate": 0.30,
        "ending_rate": 0.50,
        "filler_rate": 0.35,
        "story_rate": 0.18,
        "simile_rate": 0.10,
        "extra": {
            "nice": ["right kind"],
            "help": ["lend a hand"],
            "meeting": ["gatherin'"],
            "food": ["covered dish"],
            "friend": ["dear"],
        },
    },
    "OUT-06 / OUTLAW COUNTRY": {
        "drop_g": True,
        "double_modals": True,
        "idiom_rate": 0.45,
        "ending_rate": 0.65,
        "filler_rate": 0.40,
        "story_rate": 0.35,
        "simile_rate": 0.25,
        "extra": {
            "police": ["the law"],
            "run": ["light out"],
            "fight": ["dust-up"],
            "fast": ["wide-open"],
            "dangerous": ["mean as a snake"],
        },
    },
}

# -------------------------
# TEXT ENGINE
# -------------------------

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
    lexicon.update(extras)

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
        "it is": "it's",
        "that is": "that's",
        "there is": "there's",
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
        text = re.sub(r"\bto\b", "ta", text, flags=re.IGNORECASE)

    if settings.get("double_modals") and intensity >= 2:
        text = re.sub(r"\bI might\b", "I might could", text, flags=re.IGNORECASE)
        text = re.sub(r"\bwe might\b", "we might could", text, flags=re.IGNORECASE)
        text = re.sub(r"\bthey might\b", "they might could", text, flags=re.IGNORECASE)

    return text

def detect_emotion(text):
    lowered = text.lower()
    detected = []
    for emotion, keywords in EMOTION_KEYWORDS.items():
        if any(re.search(r"\b" + re.escape(k) + r"\b", lowered) for k in keywords):
            detected.append(emotion)
    return detected

def apply_emotional_expression(text, intensity):
    if intensity < 2:
        return text
    emotions = detect_emotion(text)
    if not emotions:
        return text

    emotion = random.choice(emotions)
    expression = random.choice(EMOTIONAL_EXPRESSIONS.get(emotion, []))
    if not expression:
        return text

    if intensity == 2 and random.random() < 0.45:
        return f"{text} — {expression}."
    if intensity >= 3 and random.random() < 0.70:
        return f"{text} — {expression}, if you ask me."
    return text

def split_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p.strip() for p in parts if p.strip()]

def style_sentence(sentence, mode, intensity):
    settings = REGIONAL_MODES[mode]
    s = sentence.strip()

    if not s:
        return ""

    # remove duplicate punctuation before adding endings
    s = re.sub(r"\s+", " ", s)

    # Fillers at beginning
    filler_rate = settings["filler_rate"] * (0.7 + 0.25 * intensity)
    if random.random() < filler_rate:
        s = f"{random.choice(PORCH_FILLERS)}, {s}"

    # Storytelling frame
    story_rate = settings["story_rate"] * (0.6 + 0.3 * intensity)
    if random.random() < story_rate:
        s = f"{random.choice(STORYTELLER_PHRASES)} {s}"

    # Simile insertion
    simile_rate = settings["simile_rate"] * (0.7 + 0.2 * intensity)
    if intensity >= 2 and random.random() < simile_rate:
        s = f"{s}, {random.choice(SOUTHERN_SIMILES)}"

    # Idiom insertion
    idiom_rate = settings["idiom_rate"] * (0.7 + 0.2 * intensity)
    if random.random() < idiom_rate:
        s = f"{s} {random.choice(IDIOMS)}"

    # Endings
    ending_rate = settings["ending_rate"] * (0.75 + 0.2 * intensity)
    if intensity >= 2 and random.random() < ending_rate:
        s = re.sub(r"[.!?]+$", "", s)
        s = f"{s}, {random.choice(SENTENCE_ENDINGS)}"

    return s

def translate(text, mode, intensity):
    if not text.strip():
        return ""

    text = apply_lexicon(text, mode)
    text = apply_grammar(text, intensity, mode)

    sentences = split_sentences(text)
    if not sentences:
        sentences = [text]

    styled = [style_sentence(sentence, mode, intensity) for sentence in sentences]
    output = " ".join(styled)
    output = apply_emotional_expression(output, intensity)

    # Capitalize first character
    if output:
        output = output[0].upper() + output[1:]
    return output

def get_random_stats():
    return {
        "idioms": len(IDIOMS),
        "endings": len(SENTENCE_ENDINGS),
        "fillers": len(PORCH_FILLERS),
        "similes": len(SOUTHERN_SIMILES),
        "story": len(STORYTELLER_PHRASES),
        "emotion_categories": len(EMOTIONAL_EXPRESSIONS),
    }

# -------------------------
# STREAMLIT UI
# -------------------------

st.set_page_config(
    page_title="Southern Text System",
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
    max-width: 720px;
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

.output-box {
    min-height: 260px;
    border: 1px solid #000000;
    padding: 18px;
    font-size: 20px;
    line-height: 1.35;
    font-weight: 700;
    text-transform: uppercase;
    background: #ffffff;
    white-space: pre-wrap;
}

.meta-row {
    display: flex;
    flex-wrap: wrap;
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

.stat-grid {
    display: grid;
    grid-template-columns: repeat(6, minmax(0, 1fr));
    gap: 8px;
    margin: 24px 0 4px 0;
}

.stat {
    border: 1px solid #000;
    padding: 10px;
    text-transform: uppercase;
    font-size: 10px;
    letter-spacing: 0.1em;
}

.stat strong {
    display: block;
    font-size: 22px;
    letter-spacing: -0.04em;
    margin-bottom: 4px;
}

@media (max-width: 800px) {
    .stat-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}
</style>
""", unsafe_allow_html=True)

stats = get_random_stats()

st.markdown(f"""
<div class="hero">
    <div class="logo">SOUTHERN TEXT SYSTEM / DIALECT ENGINE</div>
    <h1 class="title">SOUTHERN<br>TEXT<br>SYSTEM</h1>
    <div class="subtitle">
        A deep local translator for Southern American English-inspired phrasing,
        regional idioms, porch-talk cadence, folk similes, story frames, emotional tone,
        and sentence-ending variation.
    </div>
    <div class="stat-grid">
        <div class="stat"><strong>{stats["idioms"]}</strong>Idioms</div>
        <div class="stat"><strong>{stats["endings"]}</strong>Endings</div>
        <div class="stat"><strong>{stats["fillers"]}</strong>Fillers</div>
        <div class="stat"><strong>{stats["similes"]}</strong>Similes</div>
        <div class="stat"><strong>{stats["story"]}</strong>Story Frames</div>
        <div class="stat"><strong>{stats["emotion_categories"]}</strong>Emotion Sets</div>
    </div>
</div>
""", unsafe_allow_html=True)

with st.expander("SYSTEM NOTES"):
    st.write("""
This is a local rule-based translator for creative writing and entertainment.
It uses Southern-style grammar patterns such as y'all, fixin' to, might could,
dropped -g endings, regional vocabulary, idioms, sentence endings, porch fillers,
folk similes, and emotional semantic categories.

It does not claim to represent every Southern speaker or every Southern dialect.
""")

col_a, col_b, col_c = st.columns([1, 1, 1])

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

with col_c:
    st.markdown('<div class="section-label">Output Randomness</div>', unsafe_allow_html=True)
    lock_random = st.checkbox("New variation every click", value=True)

left, right = st.columns([1, 1])

with left:
    st.markdown('<div class="section-label">Input / Plain English</div>', unsafe_allow_html=True)
    input_text = st.text_area(
        "Input",
        value="I am going to ask everyone if they want to come over later because we have a very important family dinner. I am tired, but I am happy to help.",
        label_visibility="collapsed",
        height=280
    )

with right:
    st.markdown('<div class="section-label">Output / Southern Translation</div>', unsafe_allow_html=True)

    if "last_result" not in st.session_state:
        st.session_state.last_result = ""

    safe_output = html.escape(st.session_state.last_result or "TRANSLATION OUTPUT WILL APPEAR HERE.")
    st.markdown(
        f'<div class="output-box">{safe_output}</div>',
        unsafe_allow_html=True
    )

if st.button("Translate"):
    if not lock_random:
        random.seed(input_text + mode + str(intensity))
    st.session_state.last_result = translate(input_text, mode, intensity)
    st.rerun()

st.markdown(f"""
<div class="meta-row">
    <div>Preset: {mode}</div>
    <div>Intensity: {intensity}</div>
    <div>Updated: {datetime.now().strftime("%Y-%m-%d")}</div>
    <div>Localhost / Streamlit Build</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="example-title">Example Inputs</div>', unsafe_allow_html=True)

examples = [
    "You all should come over soon because dinner is almost ready.",
    "I am very tired and I need to go home quickly.",
    "Maybe we could help your friend with that problem.",
    "The children are playing near the river over there.",
    "That arrogant man thinks he is better than everyone.",
    "I am happy but nervous because the police are coming.",
    "The weather is hot and the family meeting is important.",
]

for example in examples:
    if st.button(example):
        if not lock_random:
            random.seed(example + mode + str(intensity))
        st.session_state.last_result = translate(example, mode, intensity)
        st.rerun()
