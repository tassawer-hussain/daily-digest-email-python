import dd_content
from dd_content import get_wikipedia_article
import datetime

import smtplib
from email.message import EmailMessage


class DailyDigestEmail:

    def __init__(self):
        self.content = {
            'quote': {
                'include': True,
                'content': dd_content.get_random_quote()
            },
            'weather': {
                'include': True,
                'content': dd_content.get_weather_forecast()
            },
            'twitter': {
                # 'include': False,
                # 'content': ''
                'include': True,
                'content': dd_content.get_user_tweets()
            },
            'wikipedia': {
                'include': True,
                'content': get_wikipedia_article()
            }
        }

        self.recipients_list = [
            # 'barron.stone.python@outlook.com',
            # 'barron.stone.python@gmail.com',
            'tassawer.nxb@gmail.com'
            ]
        
        self.sender_credentials = {
            'email': 'tassawer.nxb@gmail.com',
            'password': 'REMOVEMEinhqmjicogoefwdb38'
        }

    def send_email(self):
        # build email message
        msg = EmailMessage()
        msg['Subject'] = f'Daily Digest - {datetime.date.today().strftime("%d %b %Y")}'
        msg['From'] = self.sender_credentials['email']
        msg['To'] = ', '.join(self.recipients_list)

        # Add Plaintext and HTML Content
        msg_body = self.format_message()
        msg.set_content(msg_body['text'])
        msg.add_alternative(msg_body['html'], subtype='html')

        #secure connection with SMTP server and send email
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(self.sender_credentials['email'], self.sender_credentials['password'])
            server.send_message(msg)

        # with smtplib.SMTP_SSL('smtp-mail.outlook.com', 465) as smtp:
        #     smtp.login(self.sender_credentials['email'], self.sender_credentials['password'])
        #     smtp.send_message(msg)

        # with smtplib.SMTP('smtp-mail.outlook.com', 587) as smtp:
        #     smtp.ehlo()
        #     smtp.starttls()
        #     smtp.ehlo()
        #     smtp.login(self.sender_credentials['email'], self.sender_credentials['password'])
        #     smtp.send_message(msg)

    def format_message(self):
        ##############################
        ##### Generate Plaintext #####
        ##############################
        text = f'*~*~*~*~* Daily Digest - {datetime.date.today().strftime("%d %b %Y")} *~*~*~*~*\n\n'

        # format random quote
        if self.content['quote']['include'] and self.content['quote']['content']:
            text += '*~*~* Quote of the Day *~*~*\n\n'
            text += f'"{self.content["quote"]["content"]["quote"]}" - {self.content["quote"]["content"]["author"]}\n\n'

        # format weather forecast
        if self.content['weather']['include'] and self.content['weather']['content']:
            text += f'*~*~* Forecast for {self.content["weather"]["content"]["city"]}, {self.content["weather"]["content"]["country"]} *~*~*\n\n'
            for forecast in self.content['weather']['content']['periods']:
                text += f'{forecast["timestamp"].strftime("%d %b %H%M")} - {forecast["temp"]}\u00B0C | {forecast["description"]}\n'
            text += '\n'

        # format Twitter trends
        if self.content['twitter']['include'] and self.content['twitter']['content']:
            # text += '*~*~* Top Ten Twitter Trends *~*~*\n\n'
            # for trend in self.content['twitter']['content'][0:10]: # top ten
            #     text += f'{trend["name"]}\n'
            # text += '\n'
            text += '*~*~* Recent Twitter Tweets *~*~*\n\n'
            for trend in self.content['twitter']['content']: # top ten
                text += f'{trend}\n'
            text += '\n'

        # format Wikipedia article
        if self.content['wikipedia']['include'] and self.content['wikipedia']['content']:
            text += '*~*~* Daily Random Learning *~*~*\n\n'
            text += f'{self.content["wikipedia"]["content"]["title"]}\n{self.content["wikipedia"]["content"]["extract"]}'
        
        #########################
        ##### Generate HTML #####
        #########################
        html = f"""<html>
    <body>
    <center>
        <h1>Daily Digest - {datetime.date.today().strftime('%d %b %Y')}</h1>
        """

        # format random quote
        if self.content['quote']['include'] and self.content['quote']['content']:
            html += f"""
        <h2>Quote of the Day</h2>
        <i>"{self.content['quote']['content']['quote']}"</i> - {self.content['quote']['content']['author']}
        """

        # format weather forecast
        if self.content['weather']['include'] and self.content['weather']['content']:
            html += f"""
        <h2>Forecast for {self.content['weather']['content']['city']}, {self.content['weather']['content']['country']}</h2> 
        <table>
                    """

            for forecast in self.content['weather']['content']['periods']:
                html += f"""
            <tr>
                <td>
                    {forecast['timestamp'].strftime('%d %b %H%M')}
                </td>
                <td>
                    <img src="{forecast['icon']}">
                </td>
                <td>
                    {forecast['temp']}\u00B0C | {forecast['description']}
                </td>
            </tr>
                        """               

            html += """
            </table>
                    """

        # format Twitter trends
        if self.content['twitter']['include'] and self.content['twitter']['content']:
        #     html += """
        # <h2>Top Ten Twitter Trends</h2>
        #             """

        #     for trend in self.content['twitter']['content'][0:10]: # top ten
        #         html += f"""
        # <b><a href="{trend['url']}">{trend['name']}</a></b><p>
        #                 """
            html += """
        <h2>Recent Twitter Tweets</h2>
                    """

            for trend in self.content['twitter']['content']: # top ten
                html += f"""
        <p>{trend}</p>
                        """

        # format Wikipedia article
        if self.content['wikipedia']['include'] and self.content['wikipedia']['content']:
            html += f"""
        <h2>Daily Random Learning</h2>
        <h3><a href="{self.content['wikipedia']['content']['url']}">{self.content['wikipedia']['content']['title']}</a></h3>
        <table width="800">
            <tr>
                <td>{self.content['wikipedia']['content']['extract']}</td>
            </tr>
        </table>
                    """

        # footer
        html += """
    </center>
    </body>
</html>
                """

        return {'text': text, 'html': html}


if __name__ == '__main__':
    email = DailyDigestEmail()

    ##### test format_message() #####
    print('\nTesting email body generation...')
    message = email.format_message()

    # print Plaintext and HTML messages
    print('\nPlaintext email body is...')
    print(message['text'])
    print('\n------------------------------------------------------------')
    print('\nHTML email body is...')
    print(message['html'])

    # save Plaintext and HTML messages to file
    with open('assets/message_text.txt', 'w', encoding='utf-8') as f:
        f.write(message['text'])
    with open('assets/message_html.html', 'w', encoding='utf-8') as f:
        f.write(message['html'])

    ##### test send_email() #####
    print('\nSending test email...')
    email.send_email()