import base64
from sources.tools.sending_email_v2 import sending_email

data = open('image.jpg', 'rb').read() # read bytes from file
data_base64 = base64.b64encode(data)  # encode to base64 (bytes)
data_base64 = data_base64.decode()    # convert bytes to string

print(data_base64)

#html = '<html><body><img src="data:image/jpeg;base64,' + data_base64 + '"></body></html>' # embed in html
html = f'''
<body>
    <h1>Embedded Image Base64</h1>

    <p>This image is embedded in the HTML as a base64 string:</p>

    <img src="data:image/jpeg;base64,{data_base64}">
</body>
''' # embed in html
open('output.html', 'w').write(html)


sending_email(
    ifrom="vanbinh.duong@firstsolar.com",
    ito=["vanbinh.duong@firstsolar.com"],
    subject="Test Email with Embedded Image Base64",
    body_html=html,
    smtp_host="fsbridge.fs.local",
    smtp_port=25
)
   