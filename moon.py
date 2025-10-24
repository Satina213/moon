import requests
import json
from datetime import date, timedelta, datetime

today = date.today()
tomorrow = date.today() + timedelta(days=1)
current_hour = datetime.now().hour


with open('key.txt', "r") as f:
    key = f.readline().strip()
    zip = f.readline().strip()
AKey = key
local_zip = zip

def todayOrTomorrow():
    if current_hour >= 16:
        return tomorrow
    return today

url = f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{local_zip}/{todayOrTomorrow()}?key={AKey}"


r = requests.get(url)
data = r.json()
days = data["days"][0]
moonphase = days["moonphase"]
tempmax = days["tempmax"]
tempmin = days["tempmin"]
feelslikemax = days["feelslikemax"]
feelslikemin = days["feelslikemin"]
sunrise = days["sunrise"]
sunset = days["sunset"]
precip = days["precip"]
precipprob = days["precipprob"]
description = days["description"]
# print(json.dumps(data, sort_keys=True, indent=4))
###
new_moon = """   
       _..._     
     .:::::::.    
    :::::::::::   NEW  MOON
    ::::::::::: 
    `:::::::::'  
      `':::'' 
      """
waxing_crescent = """
       _..._     
     .::::. `.    
    :::::::.  :    WAXING CRESCENT
    ::::::::  :  
    `::::::' .'  
      `'::'-' 
"""
first_quarter = """
       _..._     
     .::::  `.    
    ::::::    :    FIRST QUARTER
    ::::::    :  
    `:::::   .'  
      `'::.-' 
"""
waxing_gibbous = """
       _..._     
     .::'   `.    
    :::       :    WAXING GIBBOUS
    :::       :  
    `::.     .'  
      `':..-'  
"""
full_moon = """
       _..._     
     .'     `.    
    :         :    FULL MOON
    :         :  
    `.       .'  
      `-...-'  
"""
waning_gibbous = """
       _..._     
     .'   `::.    
    :       :::    WANING GIBBOUS
    :       :::  
    `.     .::'  
      `-..:'' 
"""
last_quarter = """
       _..._     
     .'  ::::.    
    :    ::::::    LAST QUARTER
    :    ::::::  
    `.   :::::'  
      `-.::''   
"""
waning_crescent = """
       _..._     
     .' .::::.    
    :  ::::::::    WANING CRESCENT
    :  ::::::::  
    `. '::::::'  
       `-.::'' 
"""
###
def printTodayOrTomorrow():
    if todayOrTomorrow() == today:
        return "today"
    return "tomorrow"
def showMoonphase():
  if moonphase == 0:
      print(new_moon)
  elif moonphase < 0.25:
      print(waxing_crescent)
  elif moonphase == 0.25:
      print(first_quarter)
  elif moonphase < 0.5:
      print(waxing_gibbous)
  elif moonphase == 0.5:
      print(full_moon)
  elif moonphase < 0.75:
      print(waning_gibbous)
  elif moonphase == 0.75:
      print(last_quarter)
  elif moonphase < 1:
      print(waning_crescent)
  else:
      print(new_moon)
def showPrecip():
    print(f"There is a {precipprob}% chance of precipitation {printTodayOrTomorrow()}!")
    print(f"Roughly {precip} inches")
def showSun():
    sshour, ssminute, sssecond = sunset.split(":")
    sshour = str(int(sshour) - 12)
    print(f"Sunrise today is at {sunrise}")
    print(f"Sunset today is at {sshour}:{ssminute}:{sssecond}")
def showTemp():
    print(f"The high is {tempmax} and the low is {tempmin}") 
    print(f"The \"Real Feel\" high is {feelslikemax} and low is {feelslikemin}")
def showDescription():
    print(f"Today's description: {description}")

def main():
    showPrecip()
    showTemp()
    showSun()
    showMoonphase()
    showDescription()
main()
