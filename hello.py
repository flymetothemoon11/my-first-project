def greet(name):
    """名前を受け取って挨拶を返す関数"""
    return f"こんにちは、{name}さん！"


def farewell(name):
    """名前を受け取ってお別れの挨拶を返す関数"""
    return f"さようなら、{name}さん！またね！"


def main():
    print(greet("世界"))
    print(farewell("世界"))


if __name__ == "__main__":
    main()
