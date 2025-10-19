#ROOT-ME PROGRAMMING CHALLENGE "TCP - Uncompress Me"
#SOLVED BY KUROTSUKI
#https://www.root-me.org/en/Challenges/Programming/TCP-Uncompress-Me


import asyncio, re, base64, zlib

HOST = "challenge01.root-me.org"
PORT = 52022

async def connect():
    reader, writer = await asyncio.open_connection(HOST, PORT)
    print("CONNECTED")
    while True:
        responce = await reader.read(1024)
        rStrD = responce.decode("utf_8")
        print(rStrD)
        pat = re.compile(r"'((?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?)'")
        b64Values = [m.group(1) for m in pat.finditer(rStrD)]
        if not b64Values:
            print("TASK COMPLETE")
            break
        b64Value = b64Values[0]
        ZLibValue = base64.b64decode(b64Value)
        result = zlib.decompress(ZLibValue)
        resultP = result.decode("utf_8")
        print("DECODED: " + resultP)
        writer.write(result + b"\n")
        await writer.drain()

    writer.close()
    await writer.wait_closed()

asyncio.run(connect())