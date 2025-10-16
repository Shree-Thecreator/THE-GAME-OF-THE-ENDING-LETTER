import random
import time

# Sample song database for AI
song_database = [
    "Tum Hi Ho", "O Re Piya", "Aankhon Mein Teri", "Iktara", "Raabta",
    "Agar Tum Saath Ho", "Hasi Ban Gaye", "Yeh Sham Mastani", "Naino Ki Baat",
    "Dil Diyan Gallan", "Laung Da Lashkara", "Raatan Lambiyan", "Namo Namo",
    "Saiyaara", "Pardesiya", "Dhun", "Sirra", "Tum Ho Toh", "Laal Pari", "Preet Re", "Tu Hain Toh Main Hoon",
    "deewaniyat", "chamiya", "kitne dino ke baad", "aaj mere yaar ki shaadi ", "piyu bole", "zindegi har kadam",
    "you are my darling", "o my love",
]

used_songs = []
last_char = None
user_score = 0
ai_score = 0

def get_last_char(song):
    for ch in reversed(song.lower()):
        if ch.isalpha():
            return ch
    return None

def ai_turn(last_char):
    global ai_score
    options = [song for song in song_database if song[0].lower() == last_char and song not in used_songs]
    if options:
        ai_song = random.choice(options)
        used_songs.append(ai_song)
        ai_score += 1
        print(f"\n🤖 AI: {ai_song}")
        return get_last_char(ai_song)
    else:
        print("\n🤖 AI: I can't think of a song. You win! 🎉")
        return None

def user_turn():
    global last_char, user_score
    while True:
        user_song = input("\n🧑 Your turn: ").strip()
        if user_song.lower() == 'exit':
            return None
        if not user_song:
            print("Please enter a song name.")
            continue
        if user_song in used_songs:
            print("That song was already used. Try another.")
            continue
        if last_char and user_song[0].lower() != last_char:
            print(f"Your song must start with '{last_char.upper()}'. Try again.")
            continue
        used_songs.append(user_song)
        user_score += 1
        return get_last_char(user_song)

# Game start
print("🎶 Welcome to Antakshari with AI!")
print("Start with any song. Type 'exit' to quit.")

while True:
    last_char = user_turn()
    if last_char is None:
        break
    time.sleep(1)
    last_char = ai_turn(last_char)
    if last_char is None:
        break
    print(f"\n🏆 Score → You: {user_score} | AI: {ai_score}")

# Final result
print("\n🎤 Game Over!")
print(f"Final Score → You: {user_score} | AI: {ai_score}")
if user_score > ai_score:
    print("👏 You win!")
elif ai_score > user_score:
    print("🤖 AI wins!")
else:
    print("🤝 It's a tie!")