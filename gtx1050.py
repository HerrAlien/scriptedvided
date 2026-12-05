import scriptedvided
import sv_ffutils

configs = { "defaultAudioFile" : "gtx1050.ogg",\
"mediaFolder" : "F:\\Videos\\gtx1050", \
"stockFolder" : "F:\\Videos\\stock",\
"benchmarkFile" : "F:\\Videos\\gtx1050\\Benchmark_GTX1050.txt",\
"outputFolder" : "F:\\Videos\\gtx1050\\output", \
"outputFile" : "gtx1050.mp4", \
"textOpts" : {"fontcolor" : "White", "boxcolor" : "#00800080"},\
"episodes" : [],\
"youtube" : {"title" : "", \
"description" : '''''',\
"links" : '''
Track: Bliss Of Heaven - SOMM [Audio Library Release]
Music provided by Audio Library Plus
Watch: https://www.youtube.com/watch?v=JQ6mKeQLZak&t=0s
Free Download / Stream: https://alplus.io/blisss-heaven

Track: Far Far Away - Ferco [Audio Library Release]
Music provided by Audio Library Plus
Watch: https://www.youtube.com/watch?v=SrkQ3K1umlc&t=0s 
Free Download / Stream: https://alplus.io/far-far-away

Track: Ferco - Inquisitiveness
Creative Commons - Attribution 3.0 Unported (CC BY 3.0)
Free Download: https://hypeddit.com/mlsvxq
Streams: https://share.amuse.io/track/ferco-inquisitiveness
Video: https://www.youtube.com/watch?v=dhJdmwLWtFM&t=0s


Track: Inspired - MaikonMusic [Audio Library Release]
Music provided by Audio Library Plus
Watch: https://www.youtube.com/watch?v=RUkdTkk_52o&t=0s
Free Download / Stream: https://alplus.io/inspired

''', \
"tags" : "NVidia,GeForce,GTX,Pascal,1050,GTX1050,GTX 1050,AMD,Radeon,Polaris,GCN4,RX460,RX 460,RX560,RX 560",\
"language" : "EN", \
"Caption certification" : "None",\
"recording date" : None,\
"video location" : None, \
"category" : "Gaming", \
"subtitles" : None, \
"endscreen" : None, \
"cards" : None, \
},\
}

#"isChapter" : False, \

####################### intro ###############################

# this is the hook 
#  scriptedvided.nextTS\(configs\)\, *\"[0-9][0-9]\:[0-9][0-9]\.?[0-9]?[0-9]?\"
#  \"file\" *\: *\".*\"
#  \"video\" *: *\{ *\"file\" *: *\".*\" *\}
#  scriptedvided.r6sText\('.*' *\, *[0-9]*\, *[0-9]*\)
#   "timestamps" *\: *\( *"[0-9\:\.]*" *\, *"[0-9\:\.]*" *\)
#configs["episodes"].append(\
#{ "title": "A favorite of miners and gamers alike",\
#"audio" : {"timestamps" : (scriptedvided.nextTS(configs),  "" ), "volume" : 0.999, "padAudio" : 0.05 },\
#"video" : {"file":""},\
#})

configs["episodes"].append( { "title": "The Sidegrade",\
"audio" : {"timestamps" : ("00:00", ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_intro_GTX1050.mp4"},\
})
# fixed in february

configs["episodes"].append( { "title": "ARC Raiders preview",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"GTX1050_PioneerGame_2026_08_02_17_16_08_861_zoomedOnAfterburner.mp4"},\
})

configs["episodes"].append( { "title": "both cards broll",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_gtx1050_rx460_barred.mp4"},\
})

# both GPUZ
configs["episodes"].append( { "title": "The GPUs",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_gtx1050_rx460_barred.mp4"},\
})

# side by side 1060s
configs["episodes"].append( { "title": "Cooling and Thermals",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_GTX1050_inHand_barred.mp4"},\
"overlay" : { \
    "text" : ["'Heaven Benchmark, looping'",\
              "'GTX 1050 - Max. temp\: 58C, delta over ambient\: 35C'",\
              "'RX 460 - Max. temp\: 65C, delta over ambient\: 42C'",\
    ]\
}, \
})

configs["episodes"].append( { "title": "The test system",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "volume" : 0.999, "padAudio" : 0.05 },\
"overlay" : { \
    "text" : ["'Custom PC'",\
              "'CPU\: Ryzen 5 5600'",\
              "'RAM\: 32GB DDR4, 3600MHz, dual channel'",\
              "'GPU\: Sapphire RX 570'",\
    ]\
}, \
"video" : {"file":"breel_autumn_RX570.mp4"},\
})

####################### end of intro ###############################


####################### gaming section ###############################

episodes = configs["episodes"]

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "Marvel Rivals",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [sv_ffutils.ffmpegSafeString("lowest settings"),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
]}, \
"video" : {"file":"Marvel-Win64-Shipping_2025_03_15_07_57_44_978-converted.mp4"}\
})

configs["episodes"].append( { "title": "Marvel - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Marvel Rivals.png"} }, \
"video" : {"file":"Marvel-Win64-Shipping_2025_03_15_07_57_44_978-converted.mp4"}\
})

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "Cyberpunk 2077",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [sv_ffutils.ffmpegSafeString("high settings"),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
]}, \
"video" : {"file":"Cyberpunk2077_2025_04_03_16_20_09_728-converted.mp4"}\
})

configs["episodes"].append( { "title": "CP2077 - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Cyber Punk 2077.png"} }, \
"video" : {"file":"Cyberpunk2077_2025_04_03_16_20_09_728-converted.mp4", "start" : "00:05"}\
})

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "ARC Raiders",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [sv_ffutils.ffmpegSafeString("low settings"),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
]}, \
"video" : "GTX1050_PioneerGame_2026_08_02_17_16_08_861.mp4"\
})

configs["episodes"].append( { "title": "ARC - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "ARC Raiders.png"} }, \
"video" : "GTX1050_PioneerGame_2026_08_02_17_16_08_861.mp4"\
})

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "Fortnite",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [sv_ffutils.ffmpegSafeString("DX12 mode, medium settings"),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
]}, \
"video" : "gtx1050_fortnite.mkv"\
})

configs["episodes"].append( { "title": "Fortnite - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Fortnite.png"} }, \
"video" : {"file":"stock-fortnite-performance.mkv"},\
})

configs["episodes"].append(  { "title": "Control",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"overlay" : {"benchmark" : {"settings" : "1920x1080, high settings" } },\
})

configs["episodes"].append( { "title": "Control - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Control.png"} }, \
"video" : {"file":"rx580_Control_DX11_2024_07_27_22_47_25_351-converted.mp4"}\
})

configs["episodes"].append( { "title": "Doom Eternal ",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"overlay" : {"benchmark" : {"settings" : "1920x1080, low settings", } }, \
"video" : "rx570-DoomEternal.mkv"
})

configs["episodes"].append( { "title": "Doom - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Doom Eternal.png"} }, \
"video" : {"file":"stock-DoomEternal.mkv"}\
})

# single resolution
scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "Apex Legends",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [sv_ffutils.ffmpegSafeString("Low settings"),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
]}, \
"video" : "rx570-apexlegends.mkv"\
})

configs["episodes"].append( { "title": "Apex - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Apex Legends.png"} }, \
"video" : {"file":"stock-ApexLegends-1080p-low.mkv"},\
})

configs["episodes"].append( { "title": "Far Cry 6",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"overlay" : {"benchmark" : {"settings" : "1920x1080, ultra settings", } }, \
})

configs["episodes"].append( { "title": "FC6 - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Far Cry 6.png"} }, \
"video" : {"file":"FarCry6Trial_ultra.mp4"},\
})

configs["episodes"].append({ "title": "Overwatch 2",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"overlay" : { "image" : {"file" : "Overwatch 2.png"} }, \
})

configs["episodes"].append(  { "title": "RE4",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"overlay" : {"benchmark" : {"settings" : "1920x1080, balanced preset", } }, \
"video" : "rx570-RE4.mkv"\
})

configs["episodes"].append( { "title": "re4 - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Resident Evil 4.png"} }, \
"video" : {"video" : "stock-RE4.mkv" },\
})

configs["episodes"].append( { "title": "Counter-Strike 2",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"overlay" : {"benchmark" : {"settings" : "1920x1080, medium settings, no FSR", } }, \
"video":"RX570-cs2.mkv"\
})

configs["episodes"].append( { "title": "CS2 - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"video" : "stock-cs2-1080p-low.mkv",\
"overlay" : { "image" : {"file" : "Counter Strike 2.png"} }, \
})

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "Borderlands 3",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [ scriptedvided.r6sText(' ' , -1 , -1  ),\
               scriptedvided.r6sText(' ' , -1 , -1  ),\
]}, \
"video" : "RX570-Borderlands3.mkv"\
})

configs["episodes"].append( { "title": "BL3 - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"video" : "Borderlands3_2024_05_03_22_58_15_076.mp4",\
"overlay" : { "image" : {"file" : "Borderlands 3.png"} }, \
})

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "Robocop",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [ sv_ffutils.ffmpegSafeString("Low settings"),\
               scriptedvided.r6sText(' ' , -1 , -1  ),\
               scriptedvided.r6sText(' ' , -1 , -1  ),\
]}, \
})

configs["episodes"].append( { "title": "Robocop - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Robocop_ Rogue City.png"} }, \
"video" : {"file":"RoboCop-Win64-Shipping_2025_02_24_23_28_48_260.mp4"},\
})

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "The Finals",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [sv_ffutils.ffmpegSafeString("low settings"),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
              scriptedvided.r6sText(' ' , -1 , -1  ),\
]}, \
"video" : "rx570-TheFinals.mkv"\
})

configs["episodes"].append( { "title": "Finals - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "The Finals.png"} }, \
"video" : {"file":"Discovery_2025_03_15_22_55_07_819.mp4"},\
})

#redo and specify a smoother video
configs["episodes"].append( { "title": "Shadow of the Tomb Raider",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"video" : "SOTTR_gaming_highest.mp4",\
"overlay" : {"benchmark" : {"settings" : "1920x1080, very high settings" } }, \
})

configs["episodes"].append( { "title": "sottr - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"video" : "SOTTR_gaming_highest.mp4",\
"overlay" : { "image" : {"file" : "Shadow of the Tomb Raider.png"} }, \
})


####################### end of gaming section ###############################


####################### conclusion ###############################
# more ram more better
configs["episodes"].append(\
{ "title": "Conclusions",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"Polaris_Family_RX570_barred_slightlybrighter.mp4"},\
})

# mybe breel with 570 and the bar gaph?
configs["episodes"].append(\
{ "title": "More RAM - Apex",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"stock-ApexLegends-1080p-low.mkv"},\
"overlay" : { "image" : {"file" : "Apex Legends.png"} }, \
})

# mybe breel with 1060 3G and the bar gaph?
configs["episodes"].append(\
{ "title": "No need for RAM - CS2",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"stock-cs2-1080p-low.mkv"},\
"overlay" : { "image" : {"file" : "Counter Strike 2.png"} }, \
})

# breel with both, and each with an overlay for what games they play best
configs["episodes"].append(\
{ "title": "Chose based on games",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_gtx1060_3G_RX570_2_barred.mp4"},\
"overlay" : { "image" : {"file" : "rx570_gamesOverlays.png"} }, \
})

configs["episodes"].append(\
{ "title": "OLX pricing single card breel",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_autumn_RX570.mp4"},\
})

configs["episodes"].append(\
{ "title": "One extra GB worth the price",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"olx-rx570-gtx1060_3G.mkv"},\
})

configs["episodes"].append(\
{ "title": "Risky Polaris",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"mining-rigs.mkv", "start" : "00:32"},\
})

configs["episodes"].append(\
{ "title": "Second recommendation",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_gtx1060_3G_RX570_barred.mp4"},\
})

configs["episodes"].append(\
{ "title": "bye",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_autumn_RX570.mp4"},\
})

configs["backgroundTrack"] = { "audioTracks" : [ \
{"file" : "Bliss Of Heaven - SOMM [Audio Library Release]-Free Copyright-safe Music.mp3", "timestamps" : ("00:20", None ), "destinationTimestamp" : {"title" : configs["episodes"][0]["title"], "until" : "Marvel Rivals"}}, \
{"file" : "Far Far Away - Ferco _ Free Background Music _ Audio Library Release.mp3", "timestamps" : ("00:33", None ), "destinationTimestamp" : {"title" : "Marvel Rivals", "until" : "Apex - both"}}, \
{"file" : "Ferco - Inquisitiveness.ogg", "timestamps" : ("01:01", None ), "destinationTimestamp" : {"title" : "Apex - both", "until" : "The Finals"}}, \
{"file" : "Far Far Away - Ferco _ Free Background Music _ Audio Library Release.mp3", "timestamps" : ("00:33", None ), "destinationTimestamp" : {"title" : "The Finals", "until" : "Conclusions"}}, \
{"file" : "Inspired - MaikonMusic  Free Background Music  Audio Library Release.mp3", "timestamps" : ("00:10", None ), "destinationTimestamp" : {"title" : "Conclusions", "until" : "EOF"}}

##configs["episodes"].append(\
##{ "title": "Blooper",\
##"isChapter" : False,\
##"audio" : {"timestamps" : (scriptedvided.nextTS(configs),  "" ) },\
##"video" : {"file":""},\
##})

#scriptedvided.makeVideoForEpisode(configs["episodes"][8], configs)
#scriptedvided.makeVideoForEpisode(configs["episodes"][9], configs)
#scriptedvided.makeVideoForEpisode(configs["episodes"][13], configs)
#scriptedvided.makeVideoForEpisode(configs["episodes"][15], configs)
#scriptedvided.makeVideoForEpisode(configs["episodes"][16], configs)
#scriptedvided.makeVideoForEpisode(configs["episodes"][17], configs)
#scriptedvided.makeVideoForEpisode(configs["episodes"][18], configs)
#scriptedvided.makeVideoForEpisode(configs["episodes"][19], configs)
#scriptedvided.makeVideoForEpisode(configs["episodes"][20], configs)
#scriptedvided.makeVideoForEpisode(configs["episodes"][22], configs)
#scriptedvided.makeVideoForEpisode(configs["episodes"][24], configs)
# scriptedvided.makeVideoForEpisode([x for x in configs["episodes"] if x["title"] == "Counter-Strike 2"][0], configs)
scriptedvided.makeVideo(configs)

#for x in range(19,26):
#    scriptedvided.makeVideoForEpisode(configs["episodes"][x], configs)
#
# scriptedvided.makeVideo(configs)

