import os
import requests

API_URL = 'https://bit.pupth.xyz/api/v1/keys'
WEBHOOK_URL = os.environ.get('DISCORD_WEBHOOK_URL')

def fetch_and_send():
    if not WEBHOOK_URL:
        print("ไม่พบ DISCORD_WEBHOOK_URL")
        return

    try:
        response = requests.get(API_URL, timeout=15)
        response.raise_for_status()
        res_json = response.json()

        if res_json.get("success"):
            data = res_json.get("data", {})
            date_str = data.get("date", "ไม่ระบุวันที่")
            records = data.get("records", [])

            lines = [f"🎁 **อัปเดตโค้ดไอเทมประจำวันที่ {date_str}**\n"]

            for record in records:
                for key, item_info in record.items():
                    label = item_info.get("raw_label", "")
                    code = item_info.get("code", "")
                    lines.append(f"• **{label}**: `{code}`")

            message_content = "\n".join(lines)

            payload = {
                "content": message_content,
                "username": "ระบบแจกโค้ดอัตโนมัติ"
            }
            discord_res = requests.post(WEBHOOK_URL, json=payload)

            if discord_res.status_code == 204:
                print("ส่งข้อมูลเข้า Discord สำเร็จ!")
            else:
                print(f"ส่งเข้า Discord ไม่สำเร็จ: {discord_res.status_code}")
        else:
            print("API ตอบกลับว่า success: false")

    except Exception as e:
        print(f"เกิดข้อผิดพลาด: {e}")

if __name__ == "__main__":
    fetch_and_send()
