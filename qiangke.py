import requests

information = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Authorization": "eyJhbGciOiJIUzUxMiJ9.eyJ0aW1lIjoxNjYxNDE5MTAyNDA5LCJsb2dpbl91c2VyX2tleSI6IjIwMDA5MjAwNTkyIiwidG9rZW4iOiJ0ZzdkNWUyNGlvamphcDgzaHNnYjVsaTlvayJ9.s2zUgYPSy0W5cU2MF_KdM0c8zvyTDpKxwgu6Viyz9E0iAbG8XxS5k2V05Pvubq_Sf_OCIVAVDZY8KEU_-v58Xw",
    "batchId": "5ed2a2e6bb97425b8ae7d8ce138283b5",
    "Connection": "keep-alive",
    "Content-Length": "237",
    "Content-Type": "application/x-www-form-urlencoded",
    "Cookie": "UqZBpD3n3iPIDwJU9BK0+GaUSfMU+shOdMyKuI8_=v1BqFbQwSDPH1; route=69046b0d7e8a3a3e39e11ccf63bf330f; Authorization=eyJhbGciOiJIUzUxMiJ9.eyJ0aW1lIjoxNjYxNDE5MTAyNDA5LCJsb2dpbl91c2VyX2tleSI6IjIwMDA5MjAwNTkyIiwidG9rZW4iOiJ0ZzdkNWUyNGlvamphcDgzaHNnYjVsaTlvayJ9.s2zUgYPSy0W5cU2MF_KdM0c8zvyTDpKxwgu6Viyz9E0iAbG8XxS5k2V05Pvubq_Sf_OCIVAVDZY8KEU_-v58Xw",
    "Host": "xk.xidian.edu.cn",
    "Origin": "https://xk.xidian.edu.cn",
    "Referer": "https://xk.xidian.edu.cn/xsxk/elective/grablessons?batchId=5ed2a2e6bb97425b8ae7d8ce138283b5",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/104.0.0.0 Safari/537.36"
}
upload_url = "https://xk.xidian.edu.cn/xsxk/elective/clazz/add"
data = {
    "clazzType": "TJKC",
    "clazzId": "202220231CE20412601",
    "secretVal": "jIYT75Bhpt7T+kOAQ0lL24Qe4wYaaY6TriWab8PKtBEkjOtvagQgnwjKdGsbEhIrCFtD+rRnh144FsgljusqGcjpnKBLSoU+SETKxr6Ai1OMJv3ssIa/mtoY3plYhB20K7L09l15u+DS5doMeOctT68X7PjEI+ib30NblU5YYiU="
}
cookies="route=69046b0d7e8a3a3e39e11ccf63bf330f; Authorization=eyJhbGciOiJIUzUxMiJ9.eyJ0aW1lIjoxNjYxNDE5MTAyNDA5LCJsb2dpbl91c2VyX2tleSI6IjIwMDA5MjAwNTkyIiwidG9rZW4iOiJ0ZzdkNWUyNGlvamphcDgzaHNnYjVsaTlvayJ9.s2zUgYPSy0W5cU2MF_KdM0c8zvyTDpKxwgu6Viyz9E0iAbG8XxS5k2V05Pvubq_Sf_OCIVAVDZY8KEU_-v58Xw; UqZBpD3n3iPIDwJU9BK0+GaUSfMU+shOdMyKuI8_=v1CaFbQwSDZbs"
code=500
while code == 500:
    r = requests.post(upload_url, headers=information, data=data)
    code=r.json()['code']
print(code)