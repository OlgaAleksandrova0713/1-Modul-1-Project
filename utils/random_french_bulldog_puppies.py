import requests


def puppies():
    url = "https://dog.ceo/api/breed/bulldog/french/images/random"

    response = requests.get(url)

    if response.status_code == 200:
        return response.json().get("message")
    else:
        return None


if __name__ == "__main__":
    print (puppies())