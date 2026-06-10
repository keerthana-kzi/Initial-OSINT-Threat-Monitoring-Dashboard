import praw

reddit = praw.Reddit(
    client_id="YOUR_CLIENT_ID",
    client_secret="YOUR_CLIENT_SECRET",
    user_agent="osint_dashboard"
)

def collect_posts():

    posts = []

    subreddit = reddit.subreddit("cybersecurity")

    for post in subreddit.hot(limit=20):

        posts.append({
            "title": post.title
        })

    return posts