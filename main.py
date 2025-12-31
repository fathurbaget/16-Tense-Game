import tkinter as tk
from tkinter import messagebox
import pygame
pygame.mixer.init()
from PIL import Image, ImageTk


class QuizApp(tk.Tk):
    def __init__(self):
        super().__init__()
        pygame.mixer.music.load("bg_music.mp3")
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)

        self.title("Quiz 16 Tenses")
        self.geometry("1600x800")
        self.set_background("bg_image.jpeg")

        # =====================
        # DATA SOAL
        # =====================
        

        self.simple_present_questions = [
            {
                "type": "multiple",
                "question": "Manakah yang merupakan verbal simple present tense?",
                "options": [
                    "She always looks gorgeous.",
                    "I am a handsome guy.",
                    "I am eating basreng right now.",
                    "How do you feel?"
                ],
                "answer": [0, 3],
                "explanation": "Looks dan feel adalah verb bentuk V1."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini merupakan nominal simple present tense.",
                "statements": [
                    "He doesn't seem fit.",
                    "She's the class leader.",
                    "You are a gift from God.",
                    "They are not good people."
                ],
                "answer": False,
                "explanation": "Kalimat pertama memakai verb (doesn't), bukan to be."
            },
            {
                "type": "multiple",
                "question": "Pilih mana saja yang merupakan nominal simple present tense!",
                "options": [
                    "His smile is so heartwarming.",
                    "That black cat is sleeping.",
                    "My mom is the best mom in the world.",
                    "Vierico is annoying."
                ],
                "answer": [0, 2, 3],
                "explanation": "Sleeping adalah verb, lainnya adjective + to be."
            },
            {
                "type": "multiple",
                "question": "Mana saja yang merupakan kalimat simple present tense tanpa error?",
                "options": [
                    "I can't hear you.",
                    "He's father is not too old.",
                    "She love him so much.",
                    "Do she never take a bath?"
                ],
                "answer": [0],
                "explanation": "Opsi lain mengandung error grammar."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini adalah verbal simple present tense.",
                "statements": [
                    "Ferliy looks stunning.",
                    "I have 3 girlfriends.",
                    "Does he know?",
                    "I love causing troubles."
                ],
                "answer": True,
                "explanation": "Semuanya menggunakan verb (V1)."
            }
        ]
        self.present_continuous_questions = [
            {
                "type": "single",
                "question": "Dari dua kalimat ini, mana yang merupakan present continuous tense?",
                "options": [
                    "She is mesmerizing",
                    "She is sweeping"
                ],
                "answer": [1],
                "explanation": "Sweeping adalah verb + -ing yang menunjukkan aksi sedang berlangsung."
            },
            {
                "type": "multiple",
                "question": "Manakah di bawah ini yang merupakan present continuous tense?",
                "options": [
                    "Aurel is currently studying",
                    "He is the swimming teacher",
                    "That little cat of mine is purring loudly",
                    "Thoriq is looking extra cute today"
                ],
                "answer": [0, 2, 3],
                "explanation": "Opsi B adalah nominal (teacher), lainnya verb + -ing."
            },
            {
                "type": "multiple",
                "question": "Pilihlah kalimat present continuous yang TIDAK mengandung error!",
                "options": [
                    "That news are saddening",
                    "I am not believing it",
                    "The price is not worthing it",
                    "You are not disappointing me"
                ],
                "answer": [1, 3],
                "explanation": (
                    "Believing dan disappointing masih dapat dipakai secara konteks.\n"
                    "'Worthing' bukan bentuk kata kerja yang valid."
                )
            },
            {
                "type": "multiple",
                "question": "Pilih semua kalimat yang merupakan present continuous tense!",
                "options": [
                    "Hadi is not kidding",
                    "I'm lovin' it",
                    "Sharing is caring",
                    "They are playing PS5 in my room"
                ],
                "answer": [0, 1, 3],
                "explanation": (
                    "'Sharing is caring' adalah general statement.\n"
                    "'I'm lovin’ it' adalah bentuk nonformal tapi masih continuous."
                )
            },
            {
                "type": "truefalse",
                "question": "Tidak ada kalimat di bawah ini yang merupakan present continuous tense.",
                "statements": [
                    "It's burning hot here",
                    "Being an Indonesian is a blessing",
                    "Adit is a boring person",
                    "Seeing is believing"
                ],
                "answer": False,
                "explanation": (
                    "'It's burning hot here' adalah present continuous.\n"
                    "Kalimat lainnya bukan aksi yang sedang berlangsung."
                )
            }
        ]
        self.present_perfect_questions = [
            {
                "type": "single",
                "question": "Dari dua ini, pilih yang merupakan present perfect tense",
                "options": [
                    "Furina has a well written story",
                    "Furina has eaten some pieces of macaron"
                ],
                "answer": [1],
                "explanation": "'Has eaten' adalah bentuk has + V3 (present perfect)."
            },
            {
                "type": "multiple",
                "question": "Manakah yang merupakan present perfect tense?",
                "options": [
                    "An enemy has been slain",
                    "It's been stolen",
                    "I've been here for years",
                    "I've a pretty wife"
                ],
                "answer": [0, 1, 2],
                "explanation": "Has been slain, it's been stolen, dan I've been menunjukkan bentuk present perfect."
            },
            {
                "type": "truefalse",
                "question": "Semua di bawah ini adalah present perfect tense",
                "statements": [
                    "I have been waiting for you",
                    "I've watched the movie",
                    "She has been so nice to me"
                ],
                "answer": False,
                "explanation": "Hanya dua yang menggunakan pola present perfect (have/has + V3 / been)."
            },
            {
                "type": "truefalse",
                "question": "Hanya ada dua present perfect tense di bawah ini",
                "statements": [
                    "His condition's gotten worse",
                    "How long have you been here?",
                    "She has not taken a shower",
                    "He has a pointy nose"
                ],
                "answer": False,
                "explanation": "Terdapat tiga present perfect: gotten, have been, dan has not taken."
            },
            {
                "type": "truefalse",
                "question": "Tidak ada yang merupakan present perfect tense di bawah ini",
                "statements": [
                    "He's completed his school life",
                    "Rayyan has no clue about what's going on",
                    "Andin's height is above average"
                ],
                "answer": False,
                "explanation": "'He's completed' adalah present perfect."
            }
        ]
        self.present_perfect_continuous_questions = [
            {
                "type": "single",
                "question": "Dari dua ini, pilih yang merupakan present perfect continuous tense",
                "options": [
                    "I have studied all night",
                    "I have been studying all night"
                ],
                "answer": [1],
                "explanation": "Have been + V-ing menunjukkan durasi."
            },
            {
                "type": "multiple",
                "question": "Manakah yang merupakan present perfect continuous tense?",
                "options": [
                    "She has been crying",
                    "He has cried already",
                    "We've been waiting for hours",
                    "I wait every day"
                ],
                "answer": [0, 2],
                "explanation": "Been crying dan been waiting menunjukkan proses."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini adalah present perfect continuous tense",
                "statements": [
                    "I've been working nonstop",
                    "She's been feeling tired",
                    "They've been arguing lately"
                ],
                "answer": True,
                "explanation": "Semua have/has been + V-ing."
            },
            {
                "type": "truefalse",
                "question": "Hanya satu yang merupakan present perfect continuous tense di bawah ini",
                "statements": [
                    "He has written three emails",
                    "She has been writing emails",
                    "I write emails daily"
                ],
                "answer": True,
                "explanation": "Has been writing menunjukkan ongoing action."
            },
            {
                "type": "truefalse",
                "question": "Tidak ada yang merupakan present perfect continuous tense",
                "statements": [
                    "I've finished my task",
                    "She has arrived home",
                    "They have seen the movie"
                ],
                "answer": True,
                "explanation": "Semua present perfect biasa."
            }
        ]
        self.simple_past_questions = [
            {
                "type": "single",
                "question": "Dari dua ini, pilih yang merupakan simple past tense",
                "options": [
                    "She goes to school yesterday",
                    "She went to school yesterday"
                ],
                "answer": [1],
                "explanation": "Simple past menggunakan V2 untuk kejadian lampau."
            },
            {
                "type": "multiple",
                "question": "Manakah yang merupakan simple past tense?",
                "options": [
                    "I met him last night",
                    "She is meeting him now",
                    "They watched the movie together",
                    "We are watching TV"
                ],
                "answer": [0, 2],
                "explanation": "Met dan watched adalah bentuk V2."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini adalah simple past tense",
                "statements": [
                    "He lost his wallet",
                    "I finished my homework",
                    "They arrived late"
                ],
                "answer": True,
                "explanation": "Semua menggunakan V2."
            },
            {
                "type": "truefalse",
                "question": "Ada lebih dari satu simple past tense di bawah ini",
                "statements": [
                    "She was crying",
                    "He bought a new phone",
                    "They are playing games"
                ],
                "answer": False,
                "explanation": "Bought adalah V2."
            },
            {
                "type": "truefalse",
                "question": "Tidak ada yang merupakan simple past tense",
                "statements": [
                    "I am tired",
                    "She is studying",
                    "They are laughing"
                ],
                "answer": True,
                "explanation": "Semua bukan kejadian lampau."
            }
        ]
        self.past_continuous_questions = [
            {
                "type": "single",
                "question": "Dari dua ini, pilih yang merupakan past continuous tense",
                "options": [
                    "I studied when you called",
                    "I was studying when you called"
                ],
                "answer": [1],
                "explanation": "Past continuous: was/were + V-ing."
            },
            {
                "type": "multiple",
                "question": "Manakah yang merupakan past continuous tense?",
                "options": [
                    "She was crying last night",
                    "He cried last night",
                    "They were arguing earlier",
                    "We argued yesterday"
                ],
                "answer": [0, 2],
                "explanation": "Was/were + V-ing."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini adalah past continuous tense",
                "statements": [
                    "I was sleeping at 10 p.m.",
                    "They were good friends",
                    "She was doing her assignment"
                ],
                "answer": False,
                "explanation": "They were good friends adalah simple past tense."
            },
            {
                "type": "truefalse",
                "question": "Hanya ada satu past continuous tense di bawah ini",
                "statements": [
                    "They were sleeping",
                    "She was my girlfriend",
                    "You were amazing"
                ],
                "answer": True,
                "explanation": "Amazing bekerja sebagai kata sifat."
            },
            {
                "type": "truefalse",
                "question": "Tidak ada yang merupakan past continuous tense",
                "statements": [
                    "I slept early",
                    "She finished her work",
                    "They left the room"
                ],
                "answer": True,
                "explanation": "Semua simple past."
            }
        ]
        self.past_perfect_questions = [
            {
                "type": "single",
                "question": "Dari dua ini, pilih yang merupakan past perfect tense",
                "options": [
                    "I finished my work before he came",
                    "I had finished my work before he came"
                ],
                "answer": [1],
                "explanation": "Past perfect: had + V3."
            },
            {
                "type": "multiple",
                "question": "Manakah yang merupakan past perfect tense?",
                "options": [
                    "She had left before I arrived",
                    "She left before I arrived",
                    "They had eaten already",
                    "They are eating now"
                ],
                "answer": [0, 2],
                "explanation": "Had left dan had eaten adalah past perfect."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini adalah past perfect tense",
                "statements": [
                    "I had known him for years",
                    "She had finished the test",
                    "They had gone home"
                ],
                "answer": True,
                "explanation": "Semua menggunakan had + V3."
            },
            {
                "type": "single",
                "question": "Hanya ada satu past perfect tense di bawah ini",
                "options": [
                    "He had to do that",
                    "She had forgotten her keys",
                    "They are waiting outside"
                ],
                "answer": [1],
                "explanation": "Had forgotten adalah past perfect."
            },
            {
                "type": "truefalse",
                "question": "Tidak ada yang merupakan past perfect tense",
                "statements": [
                    "I finished my task",
                    "She arrived early",
                    "They played chess"
                ],
                "answer": True,
                "explanation": "Semua simple past."
            }
        ]
        self.past_perfect_continuous_questions = [
            {
                "type": "single",
                "question": "Dari dua ini, pilih yang merupakan past perfect continuous tense",
                "options": [
                    "I had worked there for years",
                    "I had been working there for years"
                ],
                "answer": [1],
                "explanation": "Past perfect continuous: had been + V-ing."
            },
            {
                "type": "multiple",
                "question": "Manakah yang merupakan past perfect continuous tense?",
                "options": [
                    "She had been crying",
                    "She had cried",
                    "They had been waiting for hours",
                    "They have been waiting for centuries"
                ],
                "answer": [0, 2],
                "explanation": "Menunjukkan durasi sebelum titik waktu di masa lalu."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini adalah past perfect continuous tense",
                "statements": [
                    "I had been studying all night",
                    "She had been feeling sick",
                    "They had been arguing before class"
                ],
                "answer": True,
                "explanation": "Semua had been + V-ing."
            },
            {
                "type": "single",
                "question": "Manakah past perfect continuous tense di bawah ini?",
                "options": [
                    "He had finished the job",
                    "She had been working overtime",
                    "They finished the task"
                ],
                "answer": [1],
                "explanation": "Had been working menunjukkan proses berkelanjutan di masa lampau."
            },
            {
                "type": "truefalse",
                "question": "Tidak ada yang merupakan past perfect continuous tense",
                "statements": [
                    "She had eaten dinner",
                    "They had arrived early",
                    "I had done my best"
                ],
                "answer": True,
                "explanation": "Semua past perfect biasa."
            }
        ]
        self.simple_future_questions = [
            {
                "type": "single",
                "question": "Dari dua ini, pilih yang merupakan simple future tense",
                "options": [
                    "I go to Jakarta tomorrow",
                    "I will go to Jakarta tomorrow"
                ],
                "answer": [1],
                "explanation": "Simple future menggunakan will + V1."
            },
            {
                "type": "multiple",
                "question": "Manakah yang merupakan simple future tense?",
                "options": [
                    "She will call you later",
                    "She is calling you now",
                    "They are going to win",
                    "They won the match"
                ],
                "answer": [0, 2],
                "explanation": "Will + V1 dan be going to termasuk simple future."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini adalah simple future tense",
                "statements": [
                    "I will help you",
                    "She is going to study abroad",
                    "He won't attend the meeting"
                ],
                "answer": True,
                "explanation": "Will dan be going to sama-sama bentuk future, won't adalah kependekan dari will not."
            },
            {
                "type": "single",
                "question": "Hanya ada satu simple future tense di bawah ini",
                "options": [
                    "She studies hard",
                    "He will buy a new laptop",
                    "They are studying now"
                ],
                "answer": [1],
                "explanation": "Will buy menunjukkan rencana masa depan."
            },
            {
                "type": "truefalse",
                "question": "Tidak ada yang merupakan simple future tense",
                "statements": [
                    "I am tired",
                    "She will be attending",
                    "They will have arrived"
                ],
                "answer": True,
                "explanation": "Semua bukan simple future."
            }
        ]
        self.future_continuous_questions = [
            {
                "type": "single",
                "question": "Dari dua ini, pilih yang merupakan future continuous tense",
                "options": [
                    "I will study at 8 p.m.",
                    "I will be studying at 8 p.m."
                ],
                "answer": [1],
                "explanation": "Future continuous: will be + V-ing."
            },
            {
                "type": "multiple",
                "question": "Manakah yang bukan merupakan future continuous tense?",
                "options": [
                    "She will be sleeping at midnight",
                    "She will sleep later",
                    "They will be waiting for you",
                    "They waited outside"
                ],
                "answer": [1, 3],
                "explanation": "Menunjukkan aktivitas yang sedang berlangsung di masa depan."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini adalah future continuous tense",
                "statements": [
                    "I will be working tomorrow",
                    "She will be preparing dinner",
                    "They will be traveling next week"
                ],
                "answer": True,
                "explanation": "Semua will be + V-ing."
            },
            {
                "type": "single",
                "question": "Hanya ada satu future continuous tense di bawah ini",
                "options": [
                    "He will finish his job",
                    "She will be reading a book",
                    "They will have been staying there"
                ],
                "answer": [1],
                "explanation": "Will be reading menunjukkan proses dalam bentuk future."
            },
            {
                "type": "truefalse",
                "question": "Tidak ada yang merupakan future continuous tense",
                "statements": [
                    "I will go home",
                    "She's gonna have dinner",
                    "They will arrive soon"
                ],
                "answer": True,
                "explanation": "Semua simple future."
            }
        ]
        self.future_perfect_questions = [
            {
                "type": "single",
                "question": "Dari dua ini, pilih yang merupakan future perfect tense",
                "options": [
                    "I will finish the report by tomorrow",
                    "I will have finished the report by tomorrow"
                ],
                "answer": [1],
                "explanation": "Future perfect: will have + V3."
            },
            {
                "type": "multiple",
                "question": "Manakah yang merupakan future perfect tense?",
                "options": [
                    "She will have completed her task",
                    "She completes her task",
                    "They will have arrived by noon",
                    "They are arriving now"
                ],
                "answer": [0, 2],
                "explanation": "Menunjukkan sesuatu sudah selesai di masa depan."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini adalah future perfect tense",
                "statements": [
                    "I will have graduated next year",
                    "She will have finished the exam",
                    "They will have left by then"
                ],
                "answer": True,
                "explanation": "Semua menggunakan will have + V3."
            },
            {
                "type": "single",
                "question": "Manakah future perfect tense di bawah ini",
                "options": [
                    "He will be studying",
                    "She will have written the report",
                    "They are studying now"
                ],
                "answer": [1],
                "explanation": "Will have written adalah future perfect."
            },
            {
                "type": "truefalse",
                "question": "Tidak ada yang merupakan future perfect tense",
                "statements": [
                    "I will go now",
                    "She will eat later",
                    "They will play football"
                ],
                "answer": True,
                "explanation": "Semua simple future."
            }
        ]
        self.future_perfect_continuous_questions = [
            {
                "type": "single",
                "question": "Dari dua ini, pilih yang merupakan future perfect continuous tense",
                "options": [
                    "I will work here for five years",
                    "I will have been working here for five years"
                ],
                "answer": [1],
                "explanation": "Future perfect continuous: will have been + V-ing."
            },
            {
                "type": "multiple",
                "question": "Manakah yang merupakan future perfect continuous tense?",
                "options": [
                    "She will have been studying for hours",
                    "She studies every day",
                    "They will have been waiting all night",
                    "They waited yesterday"
                ],
                "answer": [0, 2],
                "explanation": "Menekankan durasi sampai titik waktu masa depan."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini adalah future perfect continuous tense",
                "statements": [
                    "I will have been living here for years",
                    "She will have been working nonstop",
                    "They will have been arguing for hours"
                ],
                "answer": True,
                "explanation": "Semua will have been + V-ing."
            },
            {
                "type": "single",
                "question": "Hanya ada satu future perfect continuous tense di bawah ini",
                "options": [
                    "He will have finished his work",
                    "She will have been waiting too long",
                    "They are waiting now"
                ],
                "answer": [1],
                "explanation": "Menunjukkan proses dan durasi."
            },
            {
                "type": "truefalse",
                "question": "Tidak ada yang merupakan future perfect continuous tense",
                "statements": [
                    "I will finish soon",
                    "She will arrive later",
                    "They will go home"
                ],
                "answer": True,
                "explanation": "Semua bukan bentuk continuous."
            }
        ]
        self.simple_past_future_questions = [
            {
                "type": "single",
                "question": "Dari dua ini, pilih yang merupakan simple past future tense",
                "options": [
                    "I will help you",
                    "I would help you if I had time"
                ],
                "answer": [1],
                "explanation": "Simple past future menggunakan would + V1."
            },
            {
                "type": "multiple",
                "question": "Manakah yang merupakan simple past future tense?",
                "options": [
                    "She would call me later",
                    "She is calling me now",
                    "They were going to leave",
                    "They leave early"
                ],
                "answer": [0, 2],
                "explanation": "Would + V1 dan was/were going to menunjukkan future dari sudut pandang masa lalu."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini adalah simple past future tense",
                "statements": [
                    "I would buy a new phone",
                    "She was going to study abroad",
                    "They would not attend the meeting"
                ],
                "answer": True,
                "explanation": "Semua menunjukkan rencana masa depan dari masa lalu."
            },
            {
                "type": "single",
                "question": "Pilih mana yang merupakan simple past future tense di bawah ini",
                "options": [
                    "He studies hard",
                    "She would tell the truth",
                    "They are studying now"
                ],
                "answer": [1],
                "explanation": "Would tell adalah past future."
            },
            {
                "type": "truefalse",
                "question": "Semua ini merupakan simple past future tense",
                "statements": [
                    "I went home",
                    "She was late",
                    "They had finished"
                ],
                "answer": False,
                "explanation": "Semua adalah simple past."
            }
        ]
        self.past_future_continuous_questions = [
            {
                "type": "single",
                "question": "Dari dua ini, pilih yang merupakan past future continuous tense",
                "options": [
                    "I would study at night",
                    "I would be studying at night"
                ],
                "answer": [1],
                "explanation": "Past future continuous: would be + V-ing."
            },
            {
                "type": "multiple",
                "question": "Manakah yang merupakan past future continuous tense?",
                "options": [
                    "She would be sleeping at midnight",
                    "She sleeps at midnight",
                    "They were going to be waiting",
                    "They waited outside"
                ],
                "answer": [0, 2],
                "explanation": "Menunjukkan aktivitas yang sedang berlangsung di masa depan dari masa lalu."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini adalah past future continuous tense",
                "statements": [
                    "I would be working tomorrow",
                    "She would be preparing dinner",
                    "They would be traveling together"
                ],
                "answer": True,
                "explanation": "Semua would be + V-ing."
            },
            {
                "type": "single",
                "question": "Pilih past future continuous tense di bawah ini",
                "options": [
                    "He would have finished his work",
                    "She would be reading a book",
                    "They finished early"
                ],
                "answer": [1],
                "explanation": "Menunjukkan proses di masa depan dari masa lalu."
            },
            {
                "type": "truefalse",
                "question": "Tidak ada yang merupakan past future continuous tense",
                "statements": [
                    "I would help you",
                    "She would call him",
                    "That would be exciting"
                ],
                "answer": True,
                "explanation": "Semua simple past future."
            }
        ]
        self.past_future_perfect_questions = [
            {
                "type": "single",
                "question": "Dari dua ini, pilih yang merupakan past future perfect tense",
                "options": [
                    "I would finish the work",
                    "I would have finished the work"
                ],
                "answer": [1],
                "explanation": "Past future perfect: would have + V3."
            },
            {
                "type": "multiple",
                "question": "Manakah yang merupakan past future perfect tense?",
                "options": [
                    "She would have completed the task",
                    "She completes the task",
                    "They would have arrived earlier",
                    "They arrive late"
                ],
                "answer": [0, 2],
                "explanation": "Menunjukkan sesuatu sudah selesai dari sudut pandang masa lalu."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini adalah past future perfect tense",
                "statements": [
                    "I would have graduated earlier",
                    "She would have passed the exam",
                    "They would have left by then"
                ],
                "answer": True,
                "explanation": "Semua would have + V3."
            },
            {
                "type": "single",
                "question": "Pilih past future perfect tense di bawah ini",
                "options": [
                    "He would've been studying that night",
                    "She would have written the report",
                    "They are studying now"
                ],
                "answer": [1],
                "explanation": "Would have written adalah past future perfect."
            },
            {
                "type": "truefalse",
                "question": "Tidak ada yang merupakan past future perfect tense",
                "statements": [
                    "I would go now",
                    "She would eat later",
                    "They would play football"
                ],
                "answer": True,
                "explanation": "Semua simple past future."
            }
        ]
        self.past_future_perfect_continuous_questions = [
            {
                "type": "single",
                "question": "Dari dua ini, pilih yang merupakan past future perfect continuous tense",
                "options": [
                    "I will have been working here for years",
                    "I would have been working here for years"
                ],
                "answer": [1],
                "explanation": "Past future perfect continuous: would have been + V-ing."
            },
            {
                "type": "multiple",
                "question": "Manakah yang merupakan past future perfect continuous tense?",
                "options": [
                    "I would have been studying all night",
                    "She studies every night",
                    "They would have been waiting for hours",
                    "They had been there"
                ],
                "answer": [0, 2],
                "explanation": "Menekankan durasi sampai titik waktu dari masa lalu."
            },
            {
                "type": "truefalse",
                "question": "Semua kalimat di bawah ini adalah past future perfect continuous tense",
                "statements": [
                    "I would have been living here for years",
                    "She would have been working nonstop",
                    "They would have been arguing all day"
                ],
                "answer": True,
                "explanation": "Semua menggunakan would have been + V-ing."
            },
            {
                "type": "single",
                "question": "Pilih past future perfect continuous tense di bawah ini",
                "options": [
                    "He would have finished his work",
                    "She would have been waiting for too long",
                    "They are waiting now"
                ],
                "answer": [1],
                "explanation": "Menunjukkan proses + durasi."
            },
            {
                "type": "truefalse",
                "question": "Tidak ada yang merupakan past future perfect continuous tense",
                "statements": [
                    "I would finish soon",
                    "She would arrive later",
                    "They would go home"
                ],
                "answer": True,
                "explanation": "Semua bukan bentuk continuous."
            }
        ]





        # =====================
        # MASTER TENSE
        # =====================

        self.tenses = {
            "simple_present": {
                "name": "Simple Present Tense",
                "tips": (
                    "Digunakan untuk menyatakan fakta dan kebiasaan.\n"
                    "Terbagi menjadi nominal (S + to be) dan verbal (S + V1)."
                    ),
                "questions": self.simple_present_questions
            },

            "present_continuous": {
                "name": "Present Continuous Tense",
                "tips": (
                    "Digunakan untuk menyatakan peristiwa yang sedang berlangsung saat ini.\n"
                    "Rumus:\n"
                    "S + to be + V-ing"
                    ),
                "questions": self.present_continuous_questions
            },

            "present_perfect": {
                "name": "Present Perfect Tense",
                "tips": ("Digunakan untuk menyatakan kejadian masa lampau yang masih berefek atau pengalaman hidup.\n"
                         "Rumus:\n"
                         "S + have/has + V3"),
                "questions": self.present_perfect_questions
            },

            "present_perfect_continuous": {
                "name": "Present Perfect Continuous Tense",
                "tips": ("Telah berlangsung dan masih berlanjut hingga sekarang.\n"
                "Rumus:\n"
                "S + have/has + been + V-ing"),
                "questions": self.present_perfect_continuous_questions
            },
            
            "simple_past": {
                "name": "Simple Past Tense",
                "tips": (
                    "Digunakan untuk menyatakan fakta dan kebiasaan.\n"
                    "Terbagi menjadi nominal (S + to be) dan verbal (S + V2)."
                    ),
                "questions": self.simple_past_questions
            },

            "past_continuous": {
                "name": "Past Continuous Tense",
                "tips": (
                    "Digunakan untuk menyatakan kegiatan yang sedang berlangsung di masa lalu atau dua kejadian bersamaan.\n"
                    "Rumus:\n"
                    "S + to be + V-ing"
                    ),
                "questions": self.past_continuous_questions
            },

            "past_perfect": {
                "name": "Past Perfect Tense",
                "tips": (
                    "Digunakan untuk menyatakan kejadian yang terjadi lebih dulu sebelum kejadian lain di masa lalu.\n"
                    "Rumus:\n"
                    "S + had + V3"
                    ),
                "questions": self.past_perfect_questions
            },

            "past_perfect_continuous": {
                "name": "Past Perfect Continuous Tense",
                "tips": (
                    "Digunakan untuk menyatakan kegiatan yang berlangsung lama sebelum kejadian lain di masa lalu.\n"
                    "Rumus:\n"
                    "S + had + V3"
                    ),
                "questions": self.past_perfect_continuous_questions
            },
            "simple_future": {
                "name": "Simple Future Tense",
                "tips": (
                    "Digunakan untuk menyatakan keputusan spontan atau prediksi.\n"
                    "Terbagi menjadi nominal (S + will be + adj/noun) dan verbal (S + will + V1)."
                    ),
                "questions": self.simple_past_future_questions
            },
            "future_continuous": {
                "name": "Future Continuous Tense",
                "tips": (
                    "Digunakan untuk menyatakan kegiatan yang akan sedang berlangsung.\n"
                    "Rumus:\n"
                    "S + will be + V-ing"
                    ),
                "questions": self.future_continuous_questions
            },

            "future_perfect": {
                "name": "Future Perfect Tense",
                "tips": (
                    "Digunakan untuk menyatakan kegiatan yang akan sudah selesai.\n"
                    "Rumus:\n"
                    "S + will have + V3"
                    ),
                "questions": self.future_perfect_questions
            },

            "future_perfect_continuous": {
                "name": "Future Perfect Continuous Tense",
                "tips": (
                    "Digunakan untuk menyatakan kegiatan yang akan sudah berlangsung dalam durasi tertentu.\n"
                    "Rumus:\n"
                    "S + will have been + V-ing"
                    ),
                "questions": self.future_perfect_continuous_questions
            },

            "past_future": {
                "name": "Past Future Tense",
                "tips": (
                    "Digunakan untuk menyatakan rencana masa depan dilihat dari masa lalu.\n"
                    "Terbagi menjadi nominal (S + would be + adj/noun) dan verbal (S + would + V1)."
                    ),
                "questions": self.simple_past_future_questions
            },

            "past_future_continuous": {
                "name": "Past Future Continuous Tense",
                "tips": (
                    "Digunakan untuk menyatakan kegiatan yang akan sedang berlangsung dari sudut pandang masa lalu.\n"
                    "Rumus:\n"
                    "S + would be + V-ing"
                    ),
                "questions": self.past_future_continuous_questions
            },

            "past_future_perfect": {
                "name": "Past Future Perfect Tense",
                "tips": (
                    "Digunakan untuk menyatakan kegiatan yang akan sudah selesai dilihat dari masa lalu.\n"
                    "Rumus:\n"
                    "S + would have + V3"
                    ),
                "questions": self.past_future_perfect_questions
            },

            "past_future_perfect_continuous": {
                "name": "Past Future Perfect Continuous Tense",
                "tips": (
                    "Digunakan untuk menyatakan kegiatan yang akan sudah berlangsung lama dari masa lalu.\n"
                    "Rumus:\n"
                    "S + would have been + V-ing"
                    ),
                "questions": self.past_future_perfect_continuous_questions
            },
        }

        # =====================
        # STATE
        # =====================

        self.current_tense = None
        self.questions = []
        self.q_index = 0
        self.score = 0
        self.answer_vars = []

        self.show_home()

    # =====================
    # UTIL
    # =====================
    def set_background(self, image_path):
        self.bg_canvas = tk.Canvas(self, highlightthickness=0)
        self.bg_canvas.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.bg_image_raw = Image.open(image_path)

        def resize_bg(event):
            resized = self.bg_image_raw.resize(
                (event.width, event.height),
                Image.LANCZOS  # <-- FIX: kompatibel semua versi Pillow
            )
            self.bg_image = ImageTk.PhotoImage(resized)
            self.bg_canvas.delete("all")
            self.bg_canvas.create_image(0, 0, image=self.bg_image, anchor="nw")

        self.bg_canvas.bind("<Configure>", resize_bg)
        self.bg_canvas.lower("all")



    def clear(self):
        for w in self.winfo_children():
            if w != self.bg_canvas:
                w.destroy()


    # =====================
    # UI PAGES
    # =====================

    def show_home(self):
        self.clear()

        center = tk.Frame(self)
        center.pack(expand=True)

        tk.Label(
            center,
            text="Quiz 16 Tenses",
            font=("Arial", 36, "bold")
        ).pack(pady=40)

        tk.Button(
            center,
            text="Start",
            width=20,
            height=2,
            font=("Arial", 18, "bold"),
            command=self.show_tense_menu
        ).pack(pady=15)

        tk.Button(
            center,
            text="Quit",
            width=20,
            height=2,
            font=("Arial", 18, "bold"),
            command=self.destroy
        ).pack(pady=15)


    def show_tense_menu(self):
        self.clear()

        tk.Label(
            self,
            text="Pilih Tense",
            font=("Arial", 32, "bold")
        ).pack(pady=30)

        frame = tk.Frame(self)
        frame.pack(expand=True)

        left = tk.Frame(frame)
        right = tk.Frame(frame)
        left.pack(side="left", padx=40)
        right.pack(side="right", padx=40)

        for i, key in enumerate(self.tenses):
            parent = left if i < 8 else right
            tk.Button(
                parent,
                text=self.tenses[key]["name"],
                width=30,
                height=2,
                font=("Arial", 13),
                command=lambda k=key: self.show_tips(k)
            ).pack(pady=8)

    def show_tips(self, tense_key):
        self.clear()
        self.current_tense = tense_key
        data = self.tenses[tense_key]

        tk.Label(self, text=data["name"], font=("Arial", 22, "bold")).pack(pady=20)
        tk.Label(self, text=data["tips"], font=("Arial", 18,), wraplength=700).pack(pady=20)

        tk.Button(
            self,
            text="Markicob!",
            width=25,
            font=("Arial", 14),
            command=lambda: (
                messagebox.showinfo("Markicob!", "Mari kita coba~"),
                self.start_quiz()
            )
        ).pack(pady=10)

        tk.Button(self, text="Kembali", font=("Arial", 14), width=25, command=self.show_tense_menu).pack(pady=10)

    # =====================
    # QUIZ
    # =====================

    def start_quiz(self):
        self.questions = self.tenses[self.current_tense]["questions"]
        if not self.questions:
            messagebox.showinfo("Info", "Soal belum tersedia.")
            self.show_tense_menu()
            return

        self.q_index = 0
        self.score = 0
        self.show_question()

    def show_question(self):
        self.clear()
        q = self.questions[self.q_index]

        tk.Label(self, text=f"Soal {self.q_index + 1}", font=("Arial", 20, "bold")).pack(pady=10)
        tk.Label(self, text=q["question"], font=("Arial", 18), wraplength=700).pack(pady=10)

        self.answer_vars = []

        if q["type"] in ("single", "multiple"):
            for opt in q["options"]:
                var = tk.IntVar()
                tk.Checkbutton(self, text=opt, font=("Arial", 18), variable=var).pack(anchor="w", padx=50)
                self.answer_vars.append(var)

        else:  # true false
            for stmt in q["statements"]:
                tk.Label(self, text=f"- {stmt}", font=("Arial", 18), wraplength=650).pack(anchor="w", padx=50)

            var = tk.StringVar(value="NONE")
            
            tk.Radiobutton(self, text="True", variable=var, font=("Arial", 18), value="True").pack()
            tk.Radiobutton(self, text="False", variable=var, font=("Arial", 18), value="False").pack()

            self.answer_vars = var


        tk.Button(self, text="Submit", width=25, font=("Arial", 13), command=self.submit_answer).pack(pady=20)

    def submit_answer(self):
        q = self.questions[self.q_index]

        if q["type"] == "truefalse":
            user_answer = self.answer_vars.get() == "True"
            correct = user_answer == q["answer"]
        else:
            selected = [i for i, v in enumerate(self.answer_vars) if v.get() == 1]
            correct = set(selected) == set(q["answer"])

        if correct:
            self.score += 1
            messagebox.showinfo("Result", "Benar!")
        else:
            messagebox.showerror("Result", "Salah!")

        self.q_index += 1
        if self.q_index < len(self.questions):
            self.show_question()
        else:
            self.show_score()

    def show_score(self):
        self.clear()
        tk.Label(
            self,
            text=f"Skor kamu: {self.score} / {len(self.questions)}",
            font=("Arial", 22, "bold")
        ).pack(pady=30)

        tk.Button(self, text="Lihat Pembahasan", width=30, font=("Arial", 18), command=self.show_explanation).pack(pady=10)
        tk.Button(self, text="Kembali ke Menu", width=30, font=("Arial", 18), command=self.show_tense_menu).pack(pady=10)

    def show_explanation(self):
        self.clear()

        tense_data = self.tenses[self.current_tense]

        tk.Label(
            self,
            text=f"Pembahasan {tense_data['name']}",
            font=("Arial", 22, "bold")
        ).pack(pady=10)

        # =========================
        # SCROLLABLE AREA
        # =========================

        container = tk.Frame(self)
        container.pack(fill="both", expand=True, padx=20, pady=10)

        canvas = tk.Canvas(container)
        scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)

        scrollable_frame = tk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # =========================
        # ISI PEMBAHASAN
        # =========================

        for i, q in enumerate(tense_data["questions"], start=1):
            tk.Label(
                scrollable_frame,
                text=f"Soal {i}",
                font=("Arial", 15, "bold"),
                anchor="w"
            ).pack(anchor="w", pady=(10, 0))

            tk.Label(
                scrollable_frame,
                text=q["question"],
                wraplength=700,
                font=("Arial", 14),
                justify="left"
            ).pack(anchor="w", padx=20)

            tk.Label(
                scrollable_frame,
                text="Pembahasan: " + q["explanation"],
                wraplength=700,
                fg="green",
                font=("Arial", 14),
                justify="left"
            ).pack(anchor="w", padx=40, pady=(0, 5))

        # =========================
        # TOMBOL BAWAH
        # =========================

        tk.Button(
            self,
            text="Kembali ke Menu Tense",
            width=30,
            command=self.show_tense_menu
        ).pack(pady=10)



if __name__ == "__main__":
    QuizApp().mainloop()
