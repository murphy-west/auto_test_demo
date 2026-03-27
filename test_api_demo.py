import requests
import pytest

# 使用 httpbin.org 作为免费测试接口
BASE_URL = "https://httpbin.org"

class TestAPI:
    """接口测试示例类"""
    
    def test_get_request(self):
        """测试 GET 请求"""
        url = f"{BASE_URL}/get"
        params = {"name": "test", "age": 18}
        
        response = requests.get(url, params=params)
        
        # 断言状态码
        assert response.status_code == 200
        
        # 断言返回的 JSON 数据
        data = response.json()
        assert data["args"]["name"] == "test"
        assert data["args"]["age"] == "18"
        
        print("GET 请求测试通过")
    
    def test_post_request(self):
        """测试 POST 请求"""
        url = f"{BASE_URL}/post"
        payload = {"username": "testuser", "password": "123456"}
        
        response = requests.post(url, json=payload)
        
        # 断言状态码
        assert response.status_code == 200
        
        # 断言返回数据
        data = response.json()
        assert data["json"]["username"] == "testuser"
        assert data["json"]["password"] == "123456"
        
        print("POST 请求测试通过")
    
    def test_status_code(self):
        """测试不同的状态码"""
        # 测试 404
        url = f"{BASE_URL}/status/404"
        response = requests.get(url)
        assert response.status_code == 404
        
        # 测试 500
        url = f"{BASE_URL}/status/500"
        response = requests.get(url)
        assert response.status_code == 500
        
        print("状态码测试通过")
    
    def test_response_headers(self):
        """测试响应头"""
        url = f"{BASE_URL}/headers"
        response = requests.get(url)
        
        assert response.status_code == 200
        assert "content-type" in response.headers
        assert response.headers["content-type"] == "application/json"
        
        print("响应头测试通过")