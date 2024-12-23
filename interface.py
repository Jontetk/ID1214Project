import sys
import pandas

def no_gui():
    while True:
        command = input("Enter command: ")
        if command == "data":
            input_data = {"app":{}}            
            app_input_data = input_data["app"]
            app_input_data["release_date"] =int(input("Month you plan to release? number:"))
            app_input_data["required_age"] = int(input("Minimum age?:"))
            app_input_data["price"]= float(input("Price? in format 10.99:"))
            app_input_data["dlc_count"]=int(input("dlc amount?:"))
            app_input_data["windows"] = input("Windows support?[y/n]:").lower()
            if app_input_data["windows"] == "y":
                app_input_data["windows"] = True
            else:
                app_input_data["windows"] = False
            app_input_data["mac"] = input("Mac support?[y/n]:").lower()
            if app_input_data["mac"] == "y":
                app_input_data["mac"] = True
            else:
                app_input_data["mac"] = False
        
            app_input_data["linux"] = input("Linux support?[y/n]:").lower()
            if app_input_data["linux"] == "y":
                app_input_data["linux"] = True
            else:
                app_input_data["linux"] = False
            app_input_data["achievements"] = int(input("Number of achievements?:"))
            app_input_data["supported_languages"] = input("Supported Languages? Use , to seperate:").split(",")
            app_input_data["categories"] = input("Categories? Use , to seperate:").split(",")
            app_input_data["genres"] = input("Genres? Use , to seperate:").split(",")
            print(computedata(input_data))
        elif command == "exit":
            return None
        elif command == "langs": 
            print(['Afrikaans',
 'Albanian',
 'Amharic',
 'Arabic',
 'Armenian',
 'Assamese',
 'Azerbaijani',
 'Bangla',
 'Basque',
 'Belarusian',
 'Bosnian',
 'Bulgarian',
 'Catalan',
 'Cherokee',
 'Croatian',
 'Czech',
 'Danish',
 'Dari',
 'Dutch',
 'English',
 'Estonian',
 'Filipino',
 'Finnish',
 'French',
 'Galician',
 'Georgian',
 'German',
 'Greek',
 'Gujarati',
 'Hausa',
 'Hebrew',
 'Hindi',
 'Hungarian',
 'Icelandic',
 'Igbo',
 'Indonesian',
 'Irish',
 'Italian',
 'Japanese',
 "K'iche'",
 'Kannada',
 'Kazakh',
 'Khmer',
 'Kinyarwanda',
 'Konkani',
 'Korean',
 'Kyrgyz',
 'Latvian',
 'Lithuanian',
 'Luxembourgish',
 'Macedonian',
 'Malay',
 'Malayalam',
 'Maltese',
 'Maori',
 'Marathi',
 'Mongolian',
 'Nepali',
 'Norwegian',
 'Odia',
 'Persian',
 'Polish',
 'Portuguese',
 'Portuguese - Brazil',
 'Portuguese - Portugal',
 'Punjabi (Gurmukhi)',
 'Punjabi (Shahmukhi)',
 'Quechua',
 'Romanian',
 'Russian',
 'Scots',
 'Serbian',
 'Simplified Chinese',
 'Sindhi',
 'Sinhala',
 'Slovak',
 'Slovakian',
 'Slovenian',
 'Sorani',
 'Sotho',
 'Spanish - Latin America',
 'Spanish - Spain',
 'Swahili',
 'Swedish',
 'Tajik',
 'Tamil',
 'Tatar',
 'Telugu',
 'Thai',
 'Tigrinya',
 'Traditional Chinese',
 'Traditional Chinese (text only)',
 'Tswana',
 'Turkish',
 'Turkmen',
 'Ukrainian',
 'Urdu',
 'Uyghur',
 'Uzbek',
 'Valencian',
 'Vietnamese',
 'Welsh',
 'Wolof',
 'Xhosa',
 'Yoruba',
 'Zulu'])
        elif command == "genres":
            print(['360 Video',
 'Accounting',
 'Action',
 'Adventure',
 'Animation & Modeling',
 'Audio Production',
 'Casual',
 'Design & Illustration',
 'Documentary',
 'Early Access',
 'Education',
 'Episodic',
 'Free To Play',
 'Free to Play',
 'Game Development',
 'Gore',
 'Indie',
 'Massively Multiplayer',
 'Movie',
 'Nudity',
 'Photo Editing',
 'RPG',
 'Racing',
 'Sexual Content',
 'Short',
 'Simulation',
 'Software Training',
 'Sports',
 'Strategy',
 'Tutorial',
 'Utilities',
 'Video Production',
 'Violent',
 'Web Publishing'])
        elif command == "cats":
            print(['Captions available',
 'Co-op',
 'Commentary available',
 'Cross-Platform Multiplayer',
 'Family Sharing',
 'Full controller support',
 'HDR available',
 'In-App Purchases',
 'Includes Source SDK',
 'Includes level editor',
 'LAN Co-op',
 'LAN PvP',
 'MMO',
 'Mods',
 'Mods (require HL2)',
 'Multi-player',
 'Online Co-op',
 'Online PvP',
 'Partial Controller Support',
 'PvP',
 'Remote Play Together',
 'Remote Play on Phone',
 'Remote Play on TV',
 'Remote Play on Tablet',
 'Shared/Split Screen',
 'Shared/Split Screen Co-op',
 'Shared/Split Screen PvP',
 'Single-player',
 'Stats',
 'Steam Achievements',
 'Steam Cloud',
 'Steam Leaderboards',
 'Steam Trading Cards',
 'Steam Turn Notifications',
 'Steam Workshop',
 'SteamVR Collectibles',
 'Tracked Controller Support',
 'VR Only',
 'VR Support',
 'VR Supported',
 'Valve Anti-Cheat enabled'])
        else:
            print("Use data to answer some questions about your game\n For some inputs, , seperated input is required, for allowed input in these fileds use the commands:\n"
                  +"langs - to see all valid languages\ncats - to see all supported categories\ngenres - to see all supported genres")


def gui():
    try:
        import tkinter as tk
    except:
        print("Tkinter not installed, install tkinter or use no-gui argument")
        return None
    main_window = tk.Tk()
    main_window.title("Interface")
    window = tk.Frame(main_window,bg=main_window['bg'])
    window.pack()
    selector_frame = tk.Frame(window,bg=window["bg"])
    selector_frame.pack(pady=10)
    selector_lbl = tk.Label(selector_frame,text="Select Languages,genres,categories",bg=window['bg'])
    selector_lbl.pack(side=tk.TOP,pady=10)
    
    langs = ['Afrikaans',
 'Albanian',
 'Amharic',
 'Arabic',
 'Armenian',
 'Assamese',
 'Azerbaijani',
 'Bangla',
 'Basque',
 'Belarusian',
 'Bosnian',
 'Bulgarian',
 'Catalan',
 'Cherokee',
 'Croatian',
 'Czech',
 'Danish',
 'Dari',
 'Dutch',
 'English',
 'Estonian',
 'Filipino',
 'Finnish',
 'French',
 'Galician',
 'Georgian',
 'German',
 'Greek',
 'Gujarati',
 'Hausa',
 'Hebrew',
 'Hindi',
 'Hungarian',
 'Icelandic',
 'Igbo',
 'Indonesian',
 'Irish',
 'Italian',
 'Japanese',
 "K'iche'",
 'Kannada',
 'Kazakh',
 'Khmer',
 'Kinyarwanda',
 'Konkani',
 'Korean',
 'Kyrgyz',
 'Latvian',
 'Lithuanian',
 'Luxembourgish',
 'Macedonian',
 'Malay',
 'Malayalam',
 'Maltese',
 'Maori',
 'Marathi',
 'Mongolian',
 'Nepali',
 'Norwegian',
 'Odia',
 'Persian',
 'Polish',
 'Portuguese',
 'Portuguese - Brazil',
 'Portuguese - Portugal',
 'Punjabi (Gurmukhi)',
 'Punjabi (Shahmukhi)',
 'Quechua',
 'Romanian',
 'Russian',
 'Scots',
 'Serbian',
 'Simplified Chinese',
 'Sindhi',
 'Sinhala',
 'Slovak',
 'Slovakian',
 'Slovenian',
 'Sorani',
 'Sotho',
 'Spanish - Latin America',
 'Spanish - Spain',
 'Swahili',
 'Swedish',
 'Tajik',
 'Tamil',
 'Tatar',
 'Telugu',
 'Thai',
 'Tigrinya',
 'Traditional Chinese',
 'Traditional Chinese (text only)',
 'Tswana',
 'Turkish',
 'Turkmen',
 'Ukrainian',
 'Urdu',
 'Uyghur',
 'Uzbek',
 'Valencian',
 'Vietnamese',
 'Welsh',
 'Wolof',
 'Xhosa',
 'Yoruba',
 'Zulu']
    lang_frame = tk.Frame(selector_frame)
    lang_frame.pack(side=tk.LEFT,padx=10)
    lang_select = tk.Listbox(lang_frame,selectmode=tk.MULTIPLE,height=10,exportselection=False)
    for lang in langs:
        lang_select.insert(tk.END,lang)
    lang_select.pack(side=tk.LEFT,fill=tk.BOTH,expand=True)
    lang_scroll = tk.Scrollbar(lang_frame,orient=tk.VERTICAL)
    lang_scroll.pack(side=tk.RIGHT,fill=tk.Y)

    lang_select.config(yscrollcommand=lang_scroll.set)
    lang_scroll.config(command=lang_select.yview)
   
    gens = ['360 Video',
 'Accounting',
 'Action',
 'Adventure',
 'Animation & Modeling',
 'Audio Production',
 'Casual',
 'Design & Illustration',
 'Documentary',
 'Early Access',
 'Education',
 'Episodic',
 'Free To Play',
 'Free to Play',
 'Game Development',
 'Gore',
 'Indie',
 'Massively Multiplayer',
 'Movie',
 'Nudity',
 'Photo Editing',
 'RPG',
 'Racing',
 'Sexual Content',
 'Short',
 'Simulation',
 'Software Training',
 'Sports',
 'Strategy',
 'Tutorial',
 'Utilities',
 'Video Production',
 'Violent',
 'Web Publishing']
    gen_frame = tk.Frame(selector_frame)
    gen_frame.pack(side=tk.LEFT,padx=10)
    gen_select = tk.Listbox(gen_frame,selectmode=tk.MULTIPLE,height=10,exportselection=False)
    for gen in gens:
        gen_select.insert(tk.END,gen)
    gen_select.pack(side=tk.LEFT,fill=tk.BOTH,expand=True)
    gen_scroll = tk.Scrollbar(gen_frame,orient=tk.VERTICAL)
    gen_scroll.pack(side=tk.RIGHT,fill=tk.Y)

    gen_select.config(yscrollcommand=gen_scroll.set)
    gen_scroll.config(command=gen_select.yview)

    cats = ['Captions available',
 'Co-op',
 'Commentary available',
 'Cross-Platform Multiplayer',
 'Family Sharing',
 'Full controller support',
 'HDR available',
 'In-App Purchases',
 'Includes Source SDK',
 'Includes level editor',
 'LAN Co-op',
 'LAN PvP',
 'MMO',
 'Mods',
 'Mods (require HL2)',
 'Multi-player',
 'Online Co-op',
 'Online PvP',
 'Partial Controller Support',
 'PvP',
 'Remote Play Together',
 'Remote Play on Phone',
 'Remote Play on TV',
 'Remote Play on Tablet',
 'Shared/Split Screen',
 'Shared/Split Screen Co-op',
 'Shared/Split Screen PvP',
 'Single-player',
 'Stats',
 'Steam Achievements',
 'Steam Cloud',
 'Steam Leaderboards',
 'Steam Trading Cards',
 'Steam Turn Notifications',
 'Steam Workshop',
 'SteamVR Collectibles',
 'Tracked Controller Support',
 'VR Only',
 'VR Support',
 'VR Supported',
 'Valve Anti-Cheat enabled']
    cat_frame = tk.Frame(selector_frame)
    cat_frame.pack(side=tk.LEFT,padx=10)
    cat_select = tk.Listbox(cat_frame,selectmode=tk.MULTIPLE,height=10,exportselection=False)
    for cat in cats:
        cat_select.insert(tk.END,cat)
    cat_select.pack(side=tk.LEFT,fill=tk.BOTH,expand=True)
    cat_scroll = tk.Scrollbar(cat_frame,orient=tk.VERTICAL)
    cat_scroll.pack(side=tk.RIGHT,fill=tk.Y)

    cat_select.config(yscrollcommand=cat_scroll.set)
    cat_scroll.config(command=cat_select.yview)

    rel_date_frame = tk.Frame(window,bg=window['bg'])
    rel_date_text = tk.Text(rel_date_frame,height=1,width=20)
    rel_date_lbl = tk.Label(rel_date_frame,text="Release month",bg=window["bg"])
    rel_date_lbl.pack(side=tk.LEFT,padx=10)
    rel_date_text.pack(side=tk.RIGHT,padx=10)
    rel_date_frame.pack(pady=10)

    age_frame = tk.Frame(window,bg=window['bg'])
    age_text = tk.Text(age_frame,height=1,width=20)
    age_lbl = tk.Label(age_frame,text="Required age",bg=window["bg"])
    age_lbl.pack(side=tk.LEFT,padx=10)
    age_text.pack(side=tk.RIGHT,padx=10)
    age_frame.pack(pady=10)

    price_frame = tk.Frame(window,bg=window['bg'])
    price_text = tk.Text(price_frame,height=1,width=20)
    price_lbl = tk.Label(price_frame,text="Price",bg=window["bg"])
    price_lbl.pack(side=tk.LEFT,padx=10)
    price_text.pack(side=tk.RIGHT,padx=10)
    price_frame.pack(pady=10)

    dlc_frame = tk.Frame(window,bg=window['bg'])
    dlc_text = tk.Text(dlc_frame,height=1,width=20)
    dlc_lbl = tk.Label(dlc_frame,text="Amount of dlcs",bg=window["bg"])
    dlc_lbl.pack(side=tk.LEFT,padx=10)
    dlc_text.pack(side=tk.RIGHT,padx=10)
    dlc_frame.pack(pady=10)

    achi_frame = tk.Frame(window,bg=window['bg'])
    achi_text = tk.Text(achi_frame,height=1,width=20)
    achi_lbl = tk.Label(achi_frame,text="Amount of achievements",bg=window["bg"])
    achi_lbl.pack(side=tk.LEFT,padx=10)
    achi_text.pack(side=tk.RIGHT,padx=10)
    achi_frame.pack(pady=10)

    win_var = tk.StringVar(value="True")
    win_frame = tk.Frame(window,bg=window['bg'])
    win_rad1 = tk.Radiobutton(win_frame,text="Yes",variable=win_var,value="True")
    win_rad2 = tk.Radiobutton(win_frame,text="No",variable=win_var,value="False")
    win_lbl = tk.Label(win_frame,text="Windows support",bg = window['bg'])
    win_lbl.pack(side=tk.LEFT)
    win_rad1.pack(side=tk.LEFT)
    win_rad2.pack(side=tk.LEFT)
    win_frame.pack(pady=10)

    mac_var = tk.StringVar(value="True")
    mac_frame = tk.Frame(window,bg=window['bg'])
    mac_rad1 = tk.Radiobutton(mac_frame,text="Yes",variable=mac_var,value="True")
    mac_rad2 = tk.Radiobutton(mac_frame,text="No",variable=mac_var,value="False")
    mac_lbl = tk.Label(mac_frame,text="Mac support",bg = window['bg'])
    mac_lbl.pack(side=tk.LEFT)
    mac_rad1.pack(side=tk.LEFT)
    mac_rad2.pack(side=tk.LEFT)
    mac_frame.pack(pady=10)

    linux_var = tk.StringVar(value="True")
    linux_frame = tk.Frame(window,bg=window['bg'])
    linux_rad1 = tk.Radiobutton(linux_frame,text="Yes",variable=linux_var,value="True")
    linux_rad2 = tk.Radiobutton(linux_frame,text="No",variable=linux_var,value="False")
    linux_lbl = tk.Label(linux_frame,text="Linux support",bg = window['bg'])
    linux_lbl.pack(side=tk.LEFT)
    linux_rad1.pack(side=tk.LEFT)
    linux_rad2.pack(side=tk.LEFT)
    linux_frame.pack(pady=10)
    
    
    
    
    
    def submit_fnc():
        input_data = {"app":{}}
        app_input_data = input_data["app"]
    
        app_input_data["supported_languages"] = [langs[i] for i in lang_select.curselection()]
  
        app_input_data["categories"] = [cats[i] for i in cat_select.curselection()]
      
        app_input_data["genres"] = [gens[i] for i in gen_select.curselection()]

        app_input_data["release_date"] = int(rel_date_text.get("1.0",tk.END).strip())

        app_input_data["required_age"] = int(age_text.get("1.0",tk.END).strip())

        app_input_data["price"]= float(price_text.get("1.0",tk.END).strip())

        app_input_data["dlc_count"]=int(dlc_text.get("1.0",tk.END).strip())

        app_input_data["windows"] = eval(win_var.get())

        app_input_data["mac"] = eval(mac_var.get())

        app_input_data["linux"] = eval(linux_var.get())
  
        comp_ret = computedata(input_data)


        window.pack_forget()
        res_text.config(state="normal")
        res_text.delete('1.0', tk.END)
        res_text.insert(tk.INSERT,comp_ret)
        res_text.config(state="disabled")
        res_window.pack()



    def return_to_window():
        res_window.pack_forget()
        window.pack()





    submit_btn = tk.Button(window,text="submit",command=submit_fnc)
    submit_btn.pack()

    res_window = tk.Frame(main_window,bg=main_window['bg'])
    res_text = tk.Text(res_window,height=20,state="disabled",width=50,bg=window["bg"])
    res_text.pack()

    return_btn = tk.Button(res_window,text="Return",command=return_to_window)
    return_btn.pack(pady=10)





    window.mainloop()



def computedata(input_data):

    input_df = pandas.DataFrame.from_dict(data=input_data).transpose()

    dum_category = pandas.get_dummies(input_df["categories"].explode()).groupby(level=0).sum()
    dum_genres = pandas.get_dummies(input_df["genres"].explode()).groupby(level=0).sum()
    dum_suplang = pandas.get_dummies(input_df["supported_languages"].explode()).groupby(level=0).sum()
    input_df = input_df.join(dum_category) 
    input_df = input_df.join(dum_genres)
    input_df = input_df.join(dum_suplang)
    del input_data
    del dum_category
    del dum_genres
    del dum_suplang
    req_cols = ['Captions available',
    'Co-op',
    'Commentary available',
    'Cross-Platform Multiplayer',
    'Family Sharing',
    'Full controller support',
    'HDR available',
    'In-App Purchases',
    'Includes Source SDK',
    'Includes level editor',
    'LAN Co-op',
    'LAN PvP',
    'MMO',
    'Mods',
    'Mods (require HL2)',
    'Multi-player',
    'Online Co-op',
    'Online PvP',
    'Partial Controller Support',
    'PvP',
    'Remote Play Together',
    'Remote Play on Phone',
    'Remote Play on TV',
    'Remote Play on Tablet',
    'Shared/Split Screen',
    'Shared/Split Screen Co-op',
    'Shared/Split Screen PvP',
    'Single-player',
    'Stats',
    'Steam Achievements',
    'Steam Cloud',
    'Steam Leaderboards',
    'Steam Trading Cards',
    'Steam Turn Notifications',
    'Steam Workshop',
    'SteamVR Collectibles',
    'Tracked Controller Support',
    'VR Only',
    'VR Support',
    'VR Supported',
    'Valve Anti-Cheat enabled',
    'Captions available',
    'Co-op',
    'Commentary available',
    'Cross-Platform Multiplayer',
    'Family Sharing',
    'Full controller support',
    'HDR available',
    'In-App Purchases',
    'Includes Source SDK',
    'Includes level editor',
    'LAN Co-op',
    'LAN PvP',
    'MMO',
    'Mods',
    'Mods (require HL2)',
    'Multi-player',
    'Online Co-op',
    'Online PvP',
    'Partial Controller Support',
    'PvP',
    'Remote Play Together',
    'Remote Play on Phone',
    'Remote Play on TV',
    'Remote Play on Tablet',
    'Shared/Split Screen',
    'Shared/Split Screen Co-op',
    'Shared/Split Screen PvP',
    'Single-player',
    'Stats',
    'Steam Achievements',
    'Steam Cloud',
    'Steam Leaderboards',
    'Steam Trading Cards',
    'Steam Turn Notifications',
    'Steam Workshop',
    'SteamVR Collectibles',
    'Tracked Controller Support',
    'VR Only',
    'VR Support',
    'VR Supported',
    'Valve Anti-Cheat enabled','Afrikaans',
    'Albanian',
    'Amharic',
    'Arabic',
    'Armenian',
    'Assamese',
    'Azerbaijani',
    'Bangla',
    'Basque',
    'Belarusian',
    'Bosnian',
    'Bulgarian',
    'Catalan',
    'Cherokee',
    'Croatian',
    'Czech',
    'Danish',
    'Dari',
    'Dutch',
    'English',
    'Estonian',
    'Filipino',
    'Finnish',
    'French',
    'Galician',
    'Georgian',
    'German',
    'Greek',
    'Gujarati',
    'Hausa',
    'Hebrew',
    'Hindi',
    'Hungarian',
    'Icelandic',
    'Igbo',
    'Indonesian',
    'Irish',
    'Italian',
    'Japanese',
    "K'iche'",
    'Kannada',
    'Kazakh',
    'Khmer',
    'Kinyarwanda',
    'Konkani',
    'Korean',
    'Kyrgyz',
    'Latvian',
    'Lithuanian',
    'Luxembourgish',
    'Macedonian',
    'Malay',
    'Malayalam',
    'Maltese',
    'Maori',
    'Marathi',
    'Mongolian',
    'Nepali',
    'Norwegian',
    'Odia',
    'Persian',
    'Polish',
    'Portuguese',
    'Portuguese - Brazil',
    'Portuguese - Portugal',
    'Punjabi (Gurmukhi)',
    'Punjabi (Shahmukhi)',
    'Quechua',
    'Romanian',
    'Russian',
    'Scots',
    'Serbian',
    'Simplified Chinese',
    'Sindhi',
    'Sinhala',
    'Slovak',
    'Slovakian',
    'Slovenian',
    'Sorani',
    'Sotho',
    'Spanish - Latin America',
    'Spanish - Spain',
    'Swahili',
    'Swedish',
    'Tajik',
    'Tamil',
    'Tatar',
    'Telugu',
    'Thai',
    'Tigrinya',
    'Traditional Chinese',
    'Traditional Chinese (text only)',
    'Tswana',
    'Turkish',
    'Turkmen',
    'Ukrainian',
    'Urdu',
    'Uyghur',
    'Uzbek',
    'Valencian',
    'Vietnamese',
    'Welsh',
    'Wolof',
    'Xhosa',
    'Yoruba',
    'Zulu']
    for col in req_cols:
        if col not in input_df.columns:
            input_df[col] = 0
    ret = "OUTPUT FROM MODELE HERE"
    return ret
        


if len(sys.argv)>1 and sys.argv[1] == "no-gui":
    no_gui()
else:
    gui()






