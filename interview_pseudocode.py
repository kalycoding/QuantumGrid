"""
PSEUDOCODE ONLY (not runnable)
Company data explorer. Data files: organizations.csv, accounts.csv, posts.csv

Questions for the interview:
1. Which part of your design does each function belong to?
2. What would you change in a function to fit your design?
"""


def load_posts(path):
    # read posts.csv row by row
    # convert posted_at into one standard date format
    # skip any row whose post_id was already seen
    # treat a blank views value as unknown, not zero
    # return the list of clean posts


def save_posts(clean_posts):
    # for each post:
    #     if post_id already exists in the database -> update it
    #     otherwise -> insert it
    # return how many rows were added and how many were updated


def engagement_rate(post):
    # engagement = likes + reposts + replies
    # if views is unknown or zero -> return nothing
    # return engagement divided by views


def top_accounts(n, start_date, end_date):
    # find posts between start_date and end_date
    # add up engagement for each account
    # sort accounts from highest to lowest
    # return the first n accounts with their organization name


def posts_per_org_per_month(org_id, month):
    # check that org_id exists and month is valid, otherwise return an error
    # join organizations -> accounts -> posts
    # count the posts for that organization in that month
    # return the count


def summarize_org_activity(org_id):
    # fetch the organization's most recent posts
    # build a prompt asking for a short summary
    # call the AI model
    #     if it times out -> retry a few times, then give up
    # check the summary before accepting it
    # store the summary against org_id
    # return the summary
