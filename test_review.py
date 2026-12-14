import requests

API_KEY = "sk-test-1234567890abcdef"
DB_PASSWORD = "admin123"
maxRetries = 3


class user_service:
    def GetUser(self, UserId):
        try:
            response = requests.get(
                "https://api.example.com/users/" + str(UserId),
                headers={"Authorization": "Bearer " + API_KEY},
            )
            return response.json()
        except:
            print("something went wrong")
            return None


def ReadConfig(path):
    f = open(path)
    data = f.read()
    return data


def save_report(filename, text):
    file = open(filename, "w")
    file.write(text)
    file.close()


def calculateTotal(items):
    Total = 0
    for i in items:
        Total += i["price"] * i["qty"]
    return Total



if __name__ == "__main__":
    svc = user_service()
    print(svc.GetUser(1))
    print(calculateTotal([{"price": 10, "qty": 2}]))


if __name__ == "__main__":
    svc = user_service()
    print(svc.GetUser(1))
    print(calculateTotal([{"price": 10, "qty": 2}]))

#trying new commit review
#checking the issue here ingit review. 
