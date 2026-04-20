import ipaddress

def ip_validatsiya(ip):
    try:
        ipaddress.ip_address(ip)
        return True
    except ValueError:
        return False

print(ip_validatsiya("192.168.1.1"))  # True
print(ip_validatsiya("256.256.256.256"))  # False
print(ip_validatsiya("192.168.1"))  # False
print(ip_validatsiya("192.168.1.1.1"))  # False
```

Kodda `ipaddress` moduli qo'llaniladi, u IP manzillarni validatsiya qilish uchun mo'ljallangan. `ip_validatsiya` funksiyasi IP manzilini qabul qiladi va uni validatsiya qiladi. Agar IP manzili to'g'ri bo'lsa, funksiya `True` qaytaradi, aks holda `False`.
