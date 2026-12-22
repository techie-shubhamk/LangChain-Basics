from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
#temperature is a parameter that controls the randomness of the model's output. 
# A higher temperature (e.g., 1.0) will result in more random outputs, 
# while a lower temperature (e.g., 0.2) will make the 
# output more deterministic and focused.

# max_completion_tokens is a parameter that limits the maximum number of tokens 
# (words or word pieces)
model = ChatOpenAI(model="gpt-4o-mini",temperature=0.9,max_completion_tokens= 10) 
result = model.invoke("write a poem about the moon within 100 words.")
print(result.content)

# 0.1 temprqature is used to make the output more deterministic and focused,
#  he moon whispers secrets, soft and slow.  
# A lantern of dreams in the night’s embrace,  
# Casting shadows, a gentle trace.  

# She dances on waters, a shimmering light,  
# Guiding lost souls through the depths of night.  
# With craters like stories, ancient and wise,  
# She watches the world with her luminous eyes.  

# In phases she changes, a cycle so true,  
# From crescent to full, in a celestial hue.  
# Oh, moon of the heavens, serene and bright,  
# You cradle our wishes, our hopes in flight.


# 0.9 temperature is used to make the output more random and creative.
# Her light, a balm for hearts that ache,  
# A luminous path on dreams we make.  
# She bathes the world in gentle glow,  
# Revealing wonders, hidden slow.  

# In shadows cast, she weaves her lore,  
# A timeless tale from ancient shore.  
# With every phase, she shifts and sways,  
# A guardian of our night and days.  

# O moon, sweet muse of poets' dreams,  
# In your embrace, the universe gleams.



# 10 tokens is used to limit the maximum number of tokens (words or word pieces) 
# in the output.
# In the velvet sky, the moonlight glows