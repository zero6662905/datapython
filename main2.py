import requests
import json

def fetch_and_validate(api_url, output_file):
    response = requests.get(api_url)
    response.raise_for_status()

    data = response.json()

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

    required_fields = ["id", "title"]

    if isinstance(data, list):
        for item in data:
            for field in required_fields:
                if field not in item:
                    raise ValueError(f"Відсутнє обов'язкове поле: {field}")
    elif isinstance(data, dict):
        for field in required_fields:
            if field not in data:
                raise ValueError(f"Відсутнє обов'язкове поле: {field}")

    print("Дані успішно отримані, збережені та пройшли перевірку.")
    return data


api_url = "https://jsonplaceholder.typicode.com/posts"
fetch_and_validate(api_url, "data.json")