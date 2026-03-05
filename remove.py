import re

def clean_comment(comment):
    # Remove mentions (text starting with '@')
    comment = re.sub(r'@\w+', '', comment)

    # Remove hashtags (text starting with '#')
    comment = re.sub(r'#\w+', '', comment)

    # Remove links (URLs)
    comment = re.sub(r'http\S+', '', comment)

    # Replace multiple consecutive emojis with a single emoji
    comment = re.sub(r'([\U0001F600-\U0001F64F\U0001F300-\U0001F5FF\U0001F680-\U0001F6FF\U0001F700-\U0001F77F\U0001F780-\U0001F7FF\U0001F800-\U0001F8FF\U0001F900-\U0001F9FF\U0001FA00-\U0001FA6F\U0001FA70-\U0001FAFF\U0001FB00-\U0001FBFF\U0001FC00-\U0001FCFF\U0001FD00-\U0001FDFF\U0001FE00-\U0001FEFF\U0001FF00-\U0001FFFF\U00002702-\U000027B0\U000024C2-\U0001F251])\1+', r'\1', comment)
    
    return comment

def getscrapedcomments(url):

    comments = url

    # Create a set to store unique cleaned comments and initialize a variable for the previous comment
    unique_comments = []
    previous_comment = None

    for comment in comments:
        cleaned_comment = clean_comment(comment)
        
        if cleaned_comment != previous_comment:
            unique_comments.append(cleaned_comment)
        
        previous_comment = cleaned_comment

    unique_comments_list = unique_comments
    return unique_comments_list

