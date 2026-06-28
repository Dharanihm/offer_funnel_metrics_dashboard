from flask import Flask, render_template
import pandas as pd


app = Flask(__name__)


def load_data():

    df = pd.read_csv("data/offers.csv")

    return df



@app.route("/")
def dashboard():

    df = load_data()


    total_started = len(df)

    offers_generated = df[df["offer_generated"] == "Yes"].shape[0]

    offers_sent = df[df["offer_sent"] == "Yes"].shape[0]

    offers_viewed = df[df["offer_viewed"] == "Yes"].shape[0]

    esign_completed = df[df["esign_completed"] == "Yes"].shape[0]


    funnel = {

        "Applications Started": total_started,
        "Offers Generated": offers_generated,
        "Offers Sent": offers_sent,
        "Offers Viewed": offers_viewed,
        "E-Sign Completed": esign_completed
    }


    conversion = {

        "Offer Generation Rate":
        round((offers_generated/total_started)*100,2),

        "Offer Sent Rate":
        round((offers_sent/offers_generated)*100,2),

        "E-Sign Completion Rate":
        round((esign_completed/offers_viewed)*100,2)
    }


    return render_template(
        "index.html",
        funnel=funnel,
        conversion=conversion
    )



if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    ) 