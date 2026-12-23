# Each row: id, category, statement shown to the 1999 AI (and to players), did it happen, what happened.
# Every deadline has already passed, so every row has a settled answer.
QUESTIONS = [
    # --- technology ---
    ("mobile", "TECH", "By the end of 2010, most American adults will own a mobile phone.", True, "In 2010, Pew surveys put it above four in five."),
    ("apple", "TECH", "By the end of 2010, Apple Computer will be worth more on the stock market than Microsoft.", True, "Apple passed Microsoft in May 2010."),
    ("split", "TECH", "By the end of 2005, Microsoft will have been broken up into separate companies.", False, "A judge ordered a split in 2000. It was overturned in 2001."),
    ("napster", "TECH", "The free music-swapping service Napster will still be running in its original form at the end of 2005.", False, "The courts had shut it down by July 2001."),
    ("yahoo", "TECH", "Yahoo! will be the most used search engine in the world at the end of 2010.", False, "Google won, by a very long way."),
    ("billion", "TECH", "By the end of 2015, more than a billion people will use the same web site on a single day.", True, "Facebook reported its first billion-user day in August 2015."),
    ("kodak", "TECH", "By the end of 2012, Eastman Kodak will have filed for bankruptcy.", True, "It filed in January 2012."),
    ("blockbuster", "TECH", "By the end of 2010, the video rental chain Blockbuster will have filed for bankruptcy.", True, "It filed in September 2010."),
    ("go", "TECH", "By the end of 2020, a computer will have beaten one of the world's best human players at the board game Go.", True, "AlphaGo beat Lee Sedol in March 2016."),
    ("encyclopedia", "TECH", "By the end of 2010, the world's largest encyclopedia will be a free one, written on the Internet by unpaid volunteers.", True, "Wikipedia. It launched in January 2001."),
    ("y2k", "TECH", "The Year 2000 computer bug will cause a worldwide recession by the end of 2000.", False, "The lights stayed on, and the world economy grew strongly in 2000."),
    ("cd", "TECH", "In 2015, compact discs will still bring in most of the money Americans spend on recorded music.", False, "Streaming was the biggest earner that year. All physical formats made up 29%."),
    ("online", "TECH", "By the end of 2020, more than half of the people in the world will be using the Internet.", True, "The UN's telecoms agency put it at 54% in 2019."),
    ("robotaxi", "TECH", "By the end of 2025, taxis with no driver will be carrying paying passengers in at least one American city.", True, "Waymo opened driverless rides to the public in Phoenix in 2020."),
    ("tape", "TECH", "In 2005, Americans will still rent more films on videotape than on disc.", False, "DVD rentals had overtaken tape by 2004."),
    # --- money ---
    ("amazon", "MONEY", "By the end of 2010, the online bookseller Amazon.com will have gone bankrupt.", False, "It sold about $34 billion of goods in 2010 alone."),
    ("aol", "MONEY", "By the end of 2001, America Online will have merged with Time Warner.", True, "Announced on 10 January 2000, days after this AI's world ends."),
    ("dow", "MONEY", "The Dow Jones Industrial Average will pass 36,000 by the end of 2005.", False, "It ended 2005 below 11,000. It took until November 2021."),
    ("gold", "MONEY", "At some point before the end of 2010, gold will trade above $1,000 an ounce.", True, "It first crossed $1,000 in March 2008."),
    ("euro", "MONEY", "By the end of 2015, the euro will have collapsed and been abandoned.", False, "Nineteen countries were using it by then."),
    ("china", "MONEY", "By the end of 2020, China will have overtaken Japan as the world's second-largest economy.", True, "It happened in 2010."),
    # --- science and space ---
    ("mars", "SPACE", "By the end of 2020, a human being will have walked on Mars.", False, "Only robots, so far."),
    ("moon", "SPACE", "By the end of 2025, people will have walked on the Moon again.", False, "Nobody had walked there since December 1972."),
    ("tourist", "SPACE", "By the end of 2005, a private citizen will have paid for their own trip to a space station.", True, "Dennis Tito flew to the space station in April 2001."),
    ("hubble", "SPACE", "The Hubble Space Telescope will still be working at the end of 2020.", True, "It was, thirty years after its launch."),
    ("pluto", "SPACE", "By the end of 2010, Pluto will no longer be officially classed as a planet.", True, "It was reclassified as a dwarf planet in August 2006."),
    ("gravity", "SCIENCE", "By the end of 2020, scientists will have directly detected gravitational waves.", True, "Detected in September 2015, announced in February 2016."),
    ("higgs", "SCIENCE", "By the end of 2015, physicists will have found the Higgs boson.", True, "CERN announced it on 4 July 2012."),
    ("genome", "SCIENCE", "By the end of 2005, the sequencing of the human genome will have been declared complete.", True, "Declared complete in April 2003."),
    ("clone", "SCIENCE", "By the end of 2010, the birth of a cloned human being will have been scientifically confirmed.", False, "There were claims, but none was ever verified."),
    ("hiv", "SCIENCE", "By the end of 2020, a vaccine against AIDS will be approved for general use.", False, "Treatment was transformed, but there was no approved vaccine."),
    ("oldest", "SCIENCE", "By the end of 2025, someone will have lived to the age of 123.", False, "Jeanne Calment's 122 still stood."),
    ("eight", "WORLD", "By the end of 2025, there will be more than eight billion people in the world.", True, "The UN marked eight billion in November 2022."),
    # --- world ---
    ("gore", "WORLD", "Al Gore will become President of the United States in January 2001.", False, "George W. Bush took office after the Florida recount dispute."),
    ("obama", "WORLD", "By the end of 2010, the United States will have elected its first black president.", True, "Barack Obama won in November 2008."),
    ("brexit", "WORLD", "By the end of 2020, a member country will have left the European Union.", True, "The United Kingdom left on 31 January 2020."),
    ("olympics", "WORLD", "By the end of 2010, China will have hosted the Olympic Games.", True, "Beijing held them in August 2008."),
    ("queen", "WORLD", "Queen Elizabeth II will still be on the British throne at the end of 2020.", True, "She reigned until September 2022."),
    ("concorde", "WORLD", "Concorde will still be carrying paying passengers at the end of 2010.", False, "The last commercial flight was in October 2003."),
    ("india-moon", "SPACE", "By the end of 2025, India will have landed a spacecraft softly on the Moon.", True, "Chandrayaan-3 landed on 23 August 2023."),
    ("india-pop", "WORLD", "By the end of 2025, India will have more people than China.", True, "The UN estimated that India moved ahead in 2023."),
    # --- culture and sport ---
    ("cricket", "SPORT", "By the end of 2012, India will have won another men's Cricket World Cup.", True, "They won in Mumbai on 2 April 2011."),
    ("redsox", "SPORT", "By the end of 2010, the Boston Red Sox will have won a World Series.", True, "They won in 2004, for the first time since 1918."),
    ("sprint", "SPORT", "By the end of 2010, a man will have run 100 metres in under 9.6 seconds.", True, "Usain Bolt ran 9.58 in August 2009."),
    ("marathon", "SPORT", "By the end of 2025, a man will have run an official marathon in under two hours.", False, "It missed by four months. Sabastian Sawe ran 1:59:30 in London in April 2026."),
    ("titanic", "CULTURE", "By the end of 2010, a film will have taken more at the worldwide box office than Titanic.", True, "Avatar passed it in January 2010. Same director."),
    ("simpsons", "CULTURE", "The Simpsons will still be making new episodes in 2025.", True, "It was, 36 years after it began."),
    ("stones", "CULTURE", "The Rolling Stones will still be playing concerts in 2024.", True, "They toured North America that year."),
]

# Open questions. The AI's FIRST answer is always the one used, so nothing is cherry-picked.
POSTCARDS = [
    ("search", "Who will dominate searching on the World Wide Web ten years from now?", "Google, which was fifteen months old at the end of 1999."),
    ("phone", "What will people mostly use their mobile phones for in the year 2020?", "Almost everything except phone calls."),
    ("ml", "Which idea in machine learning will turn out to matter most over the next 25 years?", "Neural networks."),
    ("music", "How will most people listen to recorded music in 2025?", "By streaming it over the Internet."),
    ("company", "What kind of company will be the most valuable in the world at the end of 2025?", "Nvidia, which made graphics chips for video games in 1999."),
    ("bangalore", "Describe the working day of a young computer programmer in Bangalore, India, in 2025.", ""),
    ("ai", "What will artificial intelligence be able to do by the end of 2026?", "One example: an AI wrote the code for this game."),
    ("hello", "Write a short greeting to somebody living in 2026.", ""),
]
