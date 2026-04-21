import requests

url = "http://127.0.0.1:8000/detect"

image_path = "test.jpg"  # put your image name here

files = {
    "image": open(image_path, "rb")
}

response = requests.post(url, files=files)

print("Result from AI:")
print(response.json())