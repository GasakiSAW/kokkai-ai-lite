import pandas as pd

from analysis.opinion_analysis import get_opinion_summary
from analysis.vote_analysis import get_vote_summary


def get_public_comparison():

    opinions = get_opinion_summary()
    votes = get_vote_summary()

    results = []

    for opinion in opinions:

        keyword = opinion["keyword"]

        related_votes = []

        for vote in votes:

            if keyword in vote["bill"]:

                related_votes.append(vote)

        results.append({
            "keyword": keyword,
            "opinion": opinion,
            "votes": related_votes
        })

    return results
