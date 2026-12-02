
import sqlite3

# Connect to database
connection = sqlite3.connect("subscription.db")

# Temporarily disable foreign key constraints for the reset
connection.execute("PRAGMA foreign_keys = OFF")

# FULL RESET: delete existing tables
connection.execute("DROP TABLE IF EXISTS user_appeals")
connection.execute("DROP TABLE IF EXISTS user_watchlist")
connection.execute("DROP TABLE IF EXISTS contact_support")
connection.execute("DROP TABLE IF EXISTS media_details")
connection.execute("DROP TABLE IF EXISTS user_watchlist")
connection.execute("DROP TABLE IF EXISTS user_details")
connection.execute("DROP TABLE IF EXISTS subscription_details")

# Re-enable foreign key constraints
connection.execute("PRAGMA foreign_keys = ON")

# 1. Registration table
connection.execute("""
    CREATE TABLE user_details (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        account_type TEXT NOT NULL,
        subscription_type INTEGER NOT NULL DEFAULT 0
    )
""")

# 2. Media table
connection.execute("""
    CREATE TABLE media_details (
        media_id INTEGER PRIMARY KEY,
        media_name TEXT NOT NULL,
        description TEXT NOT NULL,
        media_type TEXT NOT NULL,
        image_file_name TEXT NOT NULL,
        genre TEXT NOT NULL,
        length_minutes INTEGER CHECK (length_minutes > 0),
        num_seasons_show INTEGER CHECK (num_seasons_show > 0),
        num_episodes_per_season_show INTEGER CHECK (num_episodes_per_season_show > 0)
    )
""")

# 3. Watchlist table
connection.execute("""
    CREATE TABLE user_watchlist (
        watchlist_id INTEGER PRIMARY KEY,
        user_id INTEGER NOT NULL,
        media_id INTEGER NOT NULL,
        FOREIGN KEY (user_id) REFERENCES user_details(id),
        FOREIGN KEY (media_id) REFERENCES media_details(media_id),
        UNIQUE(user_id, media_id)
    )
""")


# 4. Subscription details table
connection.execute("""
    CREATE TABLE IF NOT EXISTS subscription_details(
        subscription_id INTEGER PRIMARY KEY,
        subscription_type INTEGER NOT NULL UNIQUE CHECK (subscription_type IN (1,2)),
        subscription_price FLOAT NOT NULL
    )
""")

# Add default prices
connection.execute("""
    INSERT OR IGNORE INTO subscription_details
    (subscription_type, subscription_price)
    VALUES (1, 7.99)
""")

connection.execute("""
    INSERT OR IGNORE INTO subscription_details
    (subscription_type, subscription_price)
    VALUES (2, 12.99)
""")

# Create test user account
connection.execute("""
    INSERT INTO user_details (name, email, password, account_type, subscription_type)
    VALUES (?, ?, ?, ?, ?)
""", ("User", "user@gmail.com", "1234", "User", 0
))

connection.execute("""
    INSERT INTO user_details (name, email, password, account_type, subscription_type)
    VALUES (?, ?, ?, ?, ?)
""", ("John Doe","johndoe@gmail.com", "password", "User",0
))

# Create test admin account
connection.execute("""
    INSERT INTO user_details (name, email, password, account_type, subscription_type)
    VALUES (?, ?, ?, ?, ?)
""", ("Admin", "admin@gmail.com", "1234", "Admin", 0
))

connection.execute("""
    INSERT INTO user_details (name, email, password, account_type, subscription_type)
    VALUES (?, ?, ?, ?, ?)
""", ("Joana Doe", "joanadoe@gmail.com", "password","Admin",0
))


# Sample movie/show records
media_records = [
    (
        "Once Upon a Time",
        "A young woman discovers that fairy-tale characters are living in a mysterious town.",
        "Show", "once-upon-a-time.jpg", "drama, fantasy",
        43, 7, 22
    ),
    (
        "Up",
        "An elderly widower fulfils his lifelong dream of travelling to South America.",
        "Movie", "up.jpeg", "comedy",
        96, None, None
    ),
    (
        "The Uprising",
        "A farmer joins a growing rebellion against an oppressive king.",
        "Movie", "the-uprising.jpg", "history, drama, action",
        128, None, None
    ),
    (
        "Despicable Me",
        "A supervillain's plans change after adopting three orphaned girls.",
        "Movie", "despicable-me.jpg", "comedy",
        95, None, None
    ),
    (
        "21 Jump Street",
        "Two police officers go undercover as high school students.",
        "Movie", "21 jump street.png", "comedy, action",
        109, None, None
    ),
    (
        "The Notebook",
        "A young couple's relationship faces challenges.",
        "Movie", "notebook.png", "romance, drama",
        123, None, None
    ),
    (
        "The Vampire Diaries",
        "A teenage girl becomes involved with two vampire brothers.",
        "Show", "vampire diaries.jpg", "romance, horror",
        40, 8, 16
    ),
    (
        "The Idea of You",
        "A single mother unexpectedly falls in love with a popular singer.",
        "Movie", "The idea of you.png", "romance, drama",
        116, None, None
    ),
    (
        "2 Broke Girls",
        "Two young women from different backgrounds become friends and work together as waitresses in Brooklyn while saving money to start their own cupcake business.",
        "Show", "2brokegirls.png", "comedy",
        22, 6, 22
    ),
    (
        "The Shawshank Redemption",
        "A banker sentenced to life in prison forms an unlikely friendship and holds on to hope over two decades.",
        "Movie", "shawshank_redemption.jpg", "Drama, Crime",
        142, None, None
    ),
    (
        "The Godfather",
        "The aging head of a crime family hands control of his empire to his reluctant youngest son.",
        "Movie", "the_godfather.jpg", "Crime, Drama",
        175, None, None
    ),
    (
        "The Dark Knight",
        "Batman faces the Joker, a criminal mastermind who pushes Gotham into chaos.",
        "Movie", "the_dark_knight.jpg", "Action, Crime, Drama",
        152, None, None
    ),
    (
        "Inception",
        "A thief who steals secrets through dreams is hired to plant an idea instead.",
        "Movie", "inception.jpg", "Action, Sci-fi, Thriller",
        148, None, None
    ),
    (
        "Interstellar",
        "Explorers travel through a wormhole in search of a new home for humanity.",
        "Movie", "interstellar.jpg", "Sci-fi, Drama, Adventure",
        169, None, None
    ),
    (
        "Pulp Fiction",
        "Interlocking stories of hitmen, a boxer and a mob boss's wife in Los Angeles.",
        "Movie", "pulp_fiction.jpg", "Crime, Drama",
        154, None, None
    ),
    (
        "Forrest Gump",
        "A kind-hearted man unknowingly finds himself at the center of decades of American history.",
        "Movie", "forrest_gump.jpg", "Drama, Romance, Comedy",
        142, None, None
    ),
    (
        "The Matrix",
        "A hacker discovers the world he knows is a simulation and joins a rebellion against its makers.",
        "Movie", "the_matrix.jpg", "Action, Sci-fi",
        136, None, None
    ),
    (
        "Spirited Away",
        "A young girl trapped in a world of spirits must work in a bathhouse to save her parents.",
        "Movie", "spirited_away.jpg", "Animation, Fantasy, Family",
        125, None, None
    ),
    (
        "Toy Story",
        "A cowboy doll feels threatened when a flashy new space ranger toy arrives.",
        "Movie", "toy_story.jpg", "Animation, Comedy, Family",
        81, None, None
    ),
    (
        "Parasite",
        "A struggling family schemes its way into working for a wealthy household.",
        "Movie", "parasite.jpg", "Thriller, Drama, Comedy",
        132, None, None
    ),
    (
        "Get Out",
        "A young man's visit to his girlfriend's family estate turns increasingly unsettling.",
        "Movie", "get_out.jpg", "Horror, Mystery, Thriller",
        104, None, None
    ),
    (
        "La La Land",
        "A jazz pianist and an aspiring actress fall in love while chasing their dreams in Los Angeles.",
        "Movie", "la_la_land.jpg", "Musical, Romance, Drama",
        128, None, None
    ),
    (
        "Mad Max: Fury Road",
        "In a desert wasteland, a drifter and a rebel warrior flee a tyrant across the desert.",
        "Movie", "mad_max_fury_road.jpg", "Action, Adventure, Sci-fi",
        120, None, None
    ),
    (
        "The Lion King",
        "A young lion prince flees his kingdom after tragedy and must return to claim his place.",
        "Movie", "the_lion_king.jpg", "Animation, Musical, Family",
        88, None, None
    ),
    (
        "Titanic",
        "Two passengers from different worlds fall in love aboard the ill-fated ship.",
        "Movie", "titanic.jpg", "Romance, Drama",
        194, None, None
    ),
    (
        "Knives Out",
        "A detective investigates the death of a wealthy novelist with a family full of suspects.",
        "Movie", "knives_out.jpg", "Mystery, Comedy, Crime",
        130, None, None
    ),
    (
        "Jurassic Park",
        "A theme park of cloned dinosaurs goes wrong during a preview tour.",
        "Movie", "jurassic_park.jpg", "Adventure, Sci-fi",
        127, None, None
    ),
    (
        "Coco",
        "A boy who dreams of music journeys into the Land of the Dead to uncover his family's history.",
        "Movie", "coco.jpg", "Animation, Family, Musical, Fantasy",
        105, None, None
    ),
    (
        "The Silence of the Lambs",
        "An FBI trainee seeks help from an imprisoned killer to catch another murderer.",
        "Movie", "silence_of_the_lambs.jpg", "Thriller, Crime, Horror",
        118, None, None
    ),
    (
        "Avengers: Endgame",
        "The remaining Avengers regroup for one last attempt to undo a devastating loss.",
        "Movie", "avengers_endgame.jpg", "Action, Adventure, Sci-fi",
        181, None, None
    ),
    (
        "Breaking Bad",
        "A chemistry teacher with a terminal diagnosis turns to making drugs to secure his family's future.",
        "Show", "breaking_bad.jpg", "Crime, Drama, Thriller",
        47, 5, 12
    ),
    (
        "Stranger Things",
        "Kids in a small town uncover secret experiments and a terrifying parallel world.",
        "Show", "stranger_things.jpg", "Sci-fi, Horror, Drama",
        50, 5, 8
    ),
    (
        "The Office",
        "A mockumentary about the everyday lives of employees at a paper company branch.",
        "Show", "the_office.jpg", "Comedy",
        22, 9, 22
    ),
    (
        "Friends",
        "Six friends navigate work, love and life in New York City.",
        "Show", "friends.jpg", "Comedy, Romance",
        22, 10, 24
    ),
    (
        "Game of Thrones",
        "Noble families fight for control of the Iron Throne while an ancient threat rises in the north.",
        "Show", "game_of_thrones.jpg", "Fantasy, Drama, Adventure",
        57, 8, 9
    ),
    (
        "The Crown",
        "A dramatized look at the reign of Queen Elizabeth II.",
        "Show", "the_crown.jpg", "Drama",
        58, 6, 10
    ),
    (
        "Wednesday",
        "Wednesday Addams investigates a string of mysteries at her new boarding school.",
        "Show", "wednesday.jpg", "Comedy, Mystery, Fantasy",
        50, 2, 8
    ),
    (
        "Squid Game",
        "Hundreds of people in debt compete in deadly children's games for a huge cash prize.",
        "Show", "squid_game.jpg", "Thriller, Drama",
        55, 3, 7
    ),
    (
        "The Mandalorian",
        "A lone bounty hunter protects a mysterious child across the outer reaches of the galaxy.",
        "Show", "the_mandalorian.jpg", "Sci-fi, Action, Adventure",
        38, 3, 8
    ),
    (
        "Sherlock",
        "A modern-day Sherlock Holmes and Dr. Watson solve crimes in London.",
        "Show", "sherlock.jpg", "Crime, Mystery, Drama",
        88, 4, 3
    ),
    (
        "Avatar: The Last Airbender",
        "A young hero who can control all four elements must bring balance to a world at war.",
        "Show", "avatar_last_airbender.jpg", "Animation, Adventure, Fantasy, Family",
        23, 3, 20
    ),
    (
        "Brooklyn Nine-Nine",
        "A talented but immature detective and his squad solve cases in a Brooklyn precinct.",
        "Show", "brooklyn_nine_nine.jpg", "Comedy, Crime",
        22, 8, 19
    ),
    (
        "The Last of Us",
        "A smuggler escorts a teenage girl across a collapsed America after a global outbreak.",
        "Show", "the_last_of_us.jpg", "Drama, Horror, Adventure",
        55, 2, 8
    ),
    (
        "Money Heist",
        "A mastermind and a crew of robbers attempt the biggest heist in history.",
        "Show", "money_heist.jpg", "Crime, Thriller",
        50, 5, 8
    ),
    (
        "Dark",
        "Families in a small German town are tangled in a time-travel mystery spanning generations.",
        "Show", "dark.jpg", "Sci-fi, Mystery, Thriller",
        55, 3, 9
    ),
    (
        "Arcane",
        "Two sisters end up on opposite sides of a conflict between a rich city and its undercity.",
        "Show", "arcane.jpg", "Animation, Action, Fantasy",
        40, 2, 9
    ),
    (
        "Ted Lasso",
        "An upbeat American football coach is hired to manage an English soccer team.",
        "Show", "ted_lasso.jpg", "Comedy, Drama",
        35, 3, 11
    ),
    (
        "Bridgerton",
        "Siblings of a high-society family search for love in Regency-era London.",
        "Show", "bridgerton.jpg", "Romance, Drama",
        60, 4, 8
    ),
    (
        "The Bear",
        "A chef returns home to run his late brother's chaotic sandwich shop.",
        "Show", "the_bear.jpg", "Comedy, Drama",
        30, 4, 10
    ),
    (
        "Peaky Blinders",
        "A gang leader expands his family's criminal empire in post-war Birmingham.",
        "Show", "peaky_blinders.jpg", "Crime, Drama",
        58, 6, 6
    ),
    (
        "Black Mirror",
        "Standalone stories about the dark side of technology and modern life.",
        "Show", "black_mirror.jpg", "Sci-fi, Thriller, Drama",
        60, 7, 5
    )
]

# Insert sample records
connection.executemany("""
    INSERT INTO media_details (
        media_name, description, media_type, image_file_name,
        genre, length_minutes, num_seasons_show,
        num_episodes_per_season_show
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", media_records)

# Save and close database
connection.commit()
connection.close()

print("Database reset and initialized successfully!")
