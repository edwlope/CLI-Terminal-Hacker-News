import requests
from bs4 import BeautifulSoup


def hacker_news():
    url = f"https://news.ycombinator.com"
    res = requests.get(url)
    soup = BeautifulSoup(res.text, "html.parser")

    titles = soup.find_all("span", class_="titleline")
    scores = soup.find_all("span", class_="score")

    stories = []

    for title, score in zip(titles, scores):
        link = title.find("a")
        points = int(score.text.replace(" points", ""))
        stories.append((points, link.text, link["href"]))

    stories.sort(reverse=True)

    for i, (points, title, link) in enumerate(stories[:20]):
        print(f"{i+1}. {title} ({points} pts)")
        print(f" {link}\n")

if __name__ == "__main__":
    main()
