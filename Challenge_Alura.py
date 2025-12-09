from ollama import Client

def list_managing(list : list):
    sum_positive = 0
    sum_negative = 0
    sum_neutral = 0
    list_with_separetor = ''

    for item in list:

        if(item[4] == 'Negative'):
            sum_negative += 1
        elif(item[4] == 'Positive'):
            sum_positive += 1
        else:
            sum_neutral += 1

        list_with_separetor += str(item) + '-----'


    sum = [f'Negative = {sum_negative}', f'Positivo = {sum_positive}', f'Neutral = {sum_neutral}']
    return [sum, list_with_separetor]

client = Client(
    host="http://localhost:11434/"
)

txt_list = []
full_response_content = ''
review_list = []

with open('Reviews_App_ChatGPT.txt', 'r', encoding='utf-8') as f:
    for linha in f.readlines():
        item = linha.split('$')
        txt_list.append(item)

for item in txt_list:
    content = f"""I will pass you a review and i want you to translate this review to brazilian portuguese.
        Return to my the answer with the review translated and after the review translated use the separetor '###' for the return of an evaluation of the review.
        The evaluation of the review MUST BE 'Positive', 'Negative' or 'Neutral'.
        Examples:

        'Este produto não é bom!###Negative'
        'Este produto é bom!###Positive'
        'Este produto serviu a utilidade e nada mais.###Neutral'

        Review : {item[2]}
    """

    messages = [
    {
        'role': 'system',
        'content': 'You are a very helpful assistant.',
    },
    {
        'role': 'user',
        'content': content,
    }
    ]

    for part in client.chat('gemma3:12b', messages=messages, stream=True):
        full_response_content += part['message']['content']
    
    translated_review = full_response_content.split('###')[0]
    review_evaluation = full_response_content.split('###')[1]

    review_list.append([item[0], item[1], item[2], translated_review, review_evaluation])

    full_response_content = ''

print(review_list)

print("*" * 100)

x = list_managing(review_list)
print(x)