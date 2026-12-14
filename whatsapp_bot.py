from flask import Flask,request
from twilio.twiml.messaging_response import MessagingResponse
from ipynb.fs.full.multi_agent import langgraph_agent


## whatever file is running its name->rendered file
app = Flask(__name__)
#set endpoints = /
@app.route('/',methods=['GET'])

def test():
    return 'Tested OK...I am shravani'

##same thing just endpoint is changed
@app.route('/webhook',methods = ['POST'])
def webhook():
    incoming_msg = request.values.get('Body', '').lower()
    ##llm response
    output = langgraph_agent.invoke({'question': incoming_msg})

    
    ##response encloses msg, msg encloses output[actual]
    resp = MessagingResponse()
    msg = resp.message()
    msg.body(output)


    return str(resp) 


if __name__ == '__main__':
    app.run(port = 5000) ##dont need debug=true for production env