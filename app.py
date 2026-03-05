from fuctions import sorturl, translate, dv, ana
from remove import getscrapedcomments
from flask import Flask, render_template, request


def format_comments_as_string(comments):
    formatted_string = '\n'.join(comments)
    return formatted_string


app = Flask(__name__)

@app.route('/')# , methods = ['GET','POST'])
def index():
    return render_template('tool.html')


@app.route('/', methods = ['GET','POST'])
def getvalue():
    
    if __name__ == '__main__':
        
        userurl = request.form[f'name']
        print("sorting url")
        print("scraping comments")
        url = sorturl(userurl)
        print("normalizing comments")
        text_list = getscrapedcomments(url)
        print("analysing comments")
        #sen = translate(text_list)
        output = ana(text_list)   
        print("applying dv")
        dv(output)

    
    return render_template('pass.html', n=output)
if __name__ == '__main__':
    app.run(debug=True)
  




