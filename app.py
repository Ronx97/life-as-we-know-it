from flask import Flask, render_template
import random

app = Flask(__name__)

# Deep, meaningful quotes about life
quotes = [
    "We romanticize the stars, but forget the dark is what made them visible.",
    "Life is a lonely journey. We expect and even believe that someone will always be there for us, but that illusion fades away with age and time.",
    "To feel deeply is both a gift and a burden, you love more honestly, but you also get hurt more easily.",
    "Sometimes your heart needs more time to accept what your mind already knows.",
    "If you kill a cockroach you are a hero, if you kill a butterfly you are bad. Morality has aesthetic standards.",
    "A heart so heavy you can use it as an anchor during the storms.",
    "What a peculiar thing it is to crave meaning in a universe that owes us none.",
    "Imagine being so sensitive to rejection that the tiniest things, like someone forgetting to wave back, someone saying 'maybe later,' or someone not texting first, send you into hours of overthinking. Imagine knowing you're overreacting, but still feeling your chest tighten as if you've been abandoned. People don't understand how exhausting it is to live in a body that interprets every small distance as a loss.",
    "To be trusted is a greater compliment than being loved.",
    "Between all the chaos and expectations, I just want one quiet corner that doesn't demand anything from me, not even a smile.",
    "People who check on your soul matter more than the ones who like your pictures.",
    "The reality is, you will be everyone's favourite as long as you are doing according to them.",
    "Some things have to end, before they end you."
]

@app.route('/')
def home():
    quote = random.choice(quotes)
    return render_template('index.html', quote=quote)

@app.route('/another')
def another():
    quote = random.choice(quotes)
    return render_template('quote.html', quote=quote)

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)

