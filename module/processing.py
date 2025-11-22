def cleantext(message):
    message= message.lower()
    symbols="!@#$%^&*()_+-={}[]|:;\"'<>,.?/"
    for s in symbols:
        message=message.replace(s,"")
    words=message.split()
    return words