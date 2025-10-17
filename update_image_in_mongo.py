#!/usr/bin/env python3
"""
Script để cập nhật image tag trong MongoDB khi CI/CD chạy
"""

import os
import sys
import requests
from datetime import datetime

def update_service_image(service_name, new_image_tag, mongo_api_url):
    """Cập nhật image tag cho service trong MongoDB"""
    
    # Lấy thông tin service hiện tại
    try:
        response = requests.get(f"{mongo_api_url}/api/db/services/{service_name}")
        response.raise_for_status()
        service_data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"❌ Không thể lấy thông tin service {service_name}: {e}")
        return False
    
    # Cập nhật image tag
    service_data['deployment']['image'] = new_image_tag
    service_data['updated_at'] = datetime.utcnow().isoformat()
    
    # Cập nhật vào MongoDB
    try:
        update_response = requests.put(
            f"{mongo_api_url}/api/db/services/{service_name}",
            json=service_data,
            headers={'Content-Type': 'application/json'}
        )
        update_response.raise_for_status()
        print(f"✅ Đã cập nhật image tag cho {service_name}: {new_image_tag}")
        return True
    except requests.exceptions.RequestException as e:
        print(f"❌ Không thể cập nhật service {service_name}: {e}")
        return False

def main():
    if len(sys.argv) < 4:
        print("Usage: python update_image_in_mongo.py <service_name> <new_image_tag> <mongo_api_url>")
        print("Example: python update_image_in_mongo.py demo-v95 ghcr.io/user/demo-v95:main-abc123 https://your-dev-portal.railway.app")
        sys.exit(1)
    
    service_name = sys.argv[1]
    new_image_tag = sys.argv[2]
    mongo_api_url = sys.argv[3].rstrip('/')
    
    print(f"🔄 Cập nhật image tag cho service: {service_name}")
    print(f"📦 Image mới: {new_image_tag}")
    print(f"🌐 API URL: {mongo_api_url}")
    
    success = update_service_image(service_name, new_image_tag, mongo_api_url)
    
    if success:
        print("✅ Hoàn thành!")
        sys.exit(0)
    else:
        print("❌ Thất bại!")
        sys.exit(1)

if __name__ == "__main__":
    main()
