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
"youtube" : {"title" : "GTX 1050", \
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
"audio" : {"timestamps" : ("00:00", "00:08.9"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_intro_GTX1050.mp4", "start" : "00:03"},\
})
# fixed in february

configs["episodes"].append( { "title": "ARC Raiders preview",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "00:20" ), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"GTX1050_PioneerGame_2026_08_02_17_16_08_861_zoomedOnAfterburner.mp4"},\
})

configs["episodes"].append( { "title": "both cards broll",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "00:32.4" ), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_gtx1050_rx460_barred.mp4"},\
})

# both GPUZ
configs["episodes"].append( { "title": "The GPUs",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "00:46" ), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"gtx1050_rx460_GPUZ.mp4"},\
})

# side by side 1060s
configs["episodes"].append( { "title": "Cooling and Thermals",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "00:57" ), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_gtx1050_rx460_barred.mp4"},\
})

# side by side 1060s
configs["episodes"].append( { "title": "temps",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:15.1" ), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_GTX1050_inHand_barred.mp4"},\
"isChapter" : False,\
"overlay" : { \
    "text" : ["'Heaven Benchmark, looping'",\
              "'GTX 1050 - Max. temp\: 58C, delta over ambient\: 35C'",\
              "'RX 460 - Max. temp\: 65C, delta over ambient\: 42C'",\
    ]\
}, \
})

configs["episodes"].append( { "title": "The test system",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:24" ), "volume" : 0.999, "padAudio" : 0.05 },\
"overlay" : { \
    "text" : ["'Custom PC'",\
              "'CPU\: Ryzen 5 5600'",\
              "'RAM\: 32GB DDR4, 3600MHz, dual channel'",\
              "'GPU\: Sapphire RX 570'",\
    ]\
}, \
"video" : {"file" : "test_system_RX580.mp4" }\
})


configs["episodes"].append( { "title": "start gaming",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:35.7" ), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"Marvel-Win64-Shipping_2025_03_15_07_57_44_978-converted.mp4"}\
})



####################### end of intro ###############################


####################### gaming section ###############################

episodes = configs["episodes"]

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "Marvel Rivals",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:50.1" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [sv_ffutils.ffmpegSafeString("lowest settings"),\
              scriptedvided.r6sText('1920x1080' , 25 , 15  ),\
              scriptedvided.r6sText('1280x720' , 40 , 25  ),\
]}, \
"video" : {"file":"Marvel-Win64-Shipping_2025_03_15_07_57_44_978-converted.mp4"}\
})

configs["episodes"].append( { "title": "Marvel - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:57.8" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Marvel Rivals.png"} }, \
"video" : {"file":"Marvel-Win64-Shipping_2025_03_15_07_57_44_978-converted.mp4"}\
})

configs["episodes"].append( { "title": "Cyberpunk 2077",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "02:19.2" ), "padAudio" : 0.05 },\
"overlay" : {"benchmark" : {"settings" : "1280x720, low settings, no FSR", } }, \
"video" : {"file":"Cyberpunk2077_2025_04_03_16_20_09_728-converted.mp4"}\
})

configs["episodes"].append( { "title": "CP2077 - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "02:28" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Cyber Punk 2077.png"} }, \
"video" : {"file":"Cyberpunk2077_2025_04_03_16_20_09_728-converted.mp4", "start" : "00:05"}\
})

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "ARC Raiders",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "02:46.3" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [sv_ffutils.ffmpegSafeString("low settings"),\
              scriptedvided.r6sText('1280x720, DX12' , 75 , 56  ),\
              scriptedvided.r6sText('1280x720, DX11' , 68 , 10  ),\
]}, \
"video" : "GTX1050_PioneerGame_2026_08_02_17_16_08_861.mp4"\
})

configs["episodes"].append( { "title": "ARC - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "02:54.8" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "ARC Raiders.png"} }, \
"video" : "GTX1050_PioneerGame_2026_08_02_17_16_08_861.mp4"\
})

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "Fortnite",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "03:13.8" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [sv_ffutils.ffmpegSafeString("Performance mode, FAR view distance"),\
              scriptedvided.r6sText('1920x1080' , 129 , 95  ),\
              scriptedvided.r6sText('1600x900' , 164 , 117  ),\
              scriptedvided.r6sText('1280x720' , 214 , 145  ),\
]}, \
"video" : "gtx1050_fortnite.mkv"\
})

configs["episodes"].append( { "title": "Fortnite - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "03:20.5" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Fortnite.png"} }, \
"video" : {"file":"gtx1050_fortnite.mkv", "start" : "00:00"},\
})

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "Control",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "03:36.9" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [sv_ffutils.ffmpegSafeString("lowest settings"),\
              scriptedvided.r6sText('1920x1080' , 46 , 35  ),\
              scriptedvided.r6sText('1280x720' , 80 , 65  ),\
]}, \
"video" : {"file":"rx580_Control_DX11_2024_07_27_22_47_25_351-converted.mp4"}\
})

configs["episodes"].append( { "title": "Control - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "03:46.3" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Control.png"} }, \
"video" : {"file":"rx580_Control_DX11_2024_07_27_22_47_25_351-converted.mp4"}\
})

configs["episodes"].append( { "title": "Doom Eternal ",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "04:02.9" ), "padAudio" : 0.05 },\
"video" : "gtx1050-doometernal.mkv",\
"overlay" : {"benchmark" : {"settings" : "1280x720, low settings", } }, \
})

configs["episodes"].append( { "title": "Doom - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "04:09.4" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Doom Eternal.png"} }, \
"video" : {"file":"gtx1050-doometernal.mkv", "start" : "00:05"}\
})

# single resolution
scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "Apex Legends",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "04:26.6" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [sv_ffutils.ffmpegSafeString("Low settings"),\
              scriptedvided.r6sText('1920x1080' , 66 , 48  ),\
              scriptedvided.r6sText('1600x900' , 82 , 63  ),\
              scriptedvided.r6sText('1280x720' , 108 , 65  ),\
]}, \
"video" : "gtx1050-apexlegends.mkv"\
})

configs["episodes"].append( { "title": "Apex - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "04:37.8" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Apex Legends.png"} }, \
"video" : {"file":"gtx1050-apexlegends.mkv", "start" : "00:00"},\
})

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "Overwatch 2",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "04:53.3" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [sv_ffutils.ffmpegSafeString("Low settings"),\
              scriptedvided.r6sText('1920x1080' , 162 , 119  ),\
              scriptedvided.r6sText('1600x900'  , 220 , 156  ),\
              scriptedvided.r6sText('1280x720'  , 323 , 245  ),\
]}, \
})

configs["episodes"].append( { "title": "Overwatch - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "05:00.4" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "Overwatch 2.png"} }, \
"video" : {"file":"stock_Overwatch2_training.mp4"},\
})

configs["episodes"].append(  { "title": "RE4",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "05:20.8" ), "padAudio" : 0.05 },\
"overlay" : {"benchmark" : {"settings" : "1280x720, performance preset, no FSR", } }, \
"video" : "gtx1050-re4.mkv",\
"overlay" : { "image" : {"file" : "Resident Evil 4.png"} }, \
})

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "Counter-Strike 2",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "05:42.2" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [sv_ffutils.ffmpegSafeString("Low settings"),\
              scriptedvided.r6sText('1920x1080' , 180 , 125  ),\
              scriptedvided.r6sText('1600x900'  , 185 , 125  ),\
              scriptedvided.r6sText('1280x720'  , 203 , 124  ),\
]}, \
"video":"gtx1050-cs2.mkv"\
})

configs["episodes"].append( { "title": "CS2 - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "05:50.7" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"video" : "stock-cs2-1080p-low.mkv",\
"overlay" : { "image" : {"file" : "Counter Strike 2.png"} }, \
})

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "Borderlands 3",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "06:14.8" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [ scriptedvided.r6sText('1920x1080, very low' , 61 , 34  ),\
               scriptedvided.r6sText('1920x1080, low' , 50 , 26  ),\
               scriptedvided.r6sText('1600x900, low' , 63 , 48  ),\
               scriptedvided.r6sText('1600x900, medium' , 50 , 38  ),\
               scriptedvided.r6sText('1280x720, high' , 39 , 29  ),\
]}, \
"video" : "Borderlands3_2024_05_03_22_58_15_076.mp4",\
})

configs["episodes"].append( { "title": "BL3 - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "06:32" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"video" : "Borderlands3_2024_05_03_22_58_15_076.mp4",\
"overlay" : { "image" : {"file" : "Borderlands 3.png"} }, \
})

#redo and specify a smoother video
configs["episodes"].append( { "title": "Shadow of the Tomb Raider",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "06:44.6" ), "padAudio" : 0.05 },\
"video" : "SOTTR_gaming_highest.mp4",\
"overlay" : {"benchmark" : {"settings" : "1920x1080, low settings" } }, \
})

scriptedvided.addEpisodeWithTextOverlay(episodes, { "title": "The Finals",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "07:01.5" ), "padAudio" : 0.05 },\
"overlay" : { \
    "text" : [sv_ffutils.ffmpegSafeString("low settings"),\
              scriptedvided.r6sText('1600x900' , 69 , 49  ),\
              scriptedvided.r6sText('1280x720' , 95 , 68  ),\
]}, \
"video" : "gtx1050-thefinals-900p.mkv"\
})

configs["episodes"].append( { "title": "Finals - both",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "07:11.5" ), "padAudio" : 0.05 },\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "The Finals.png"} }, \
"video" : "gtx1050-thefinals-900p.mkv"\
})

####################### end of gaming section ###############################


####################### conclusion ###############################
# more ram more better
configs["episodes"].append(\
{ "title": "Conclusions",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "07:19.4" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_GTX1050_inGrass_barred.mp4"},\
})

configs["episodes"].append(\
{ "title": "lower power consumption",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "07:24.5" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : "breel_GTX1050_inHand_barred.mp4"\
})

configs["episodes"].append(\
{ "title": "pricing 1",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "07:28.8" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : "breel_gtx1050_rx460_barred.mp4"\
})

configs["episodes"].append(\
{ "title": "but it does not",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "07:40.5" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : "gtx1050_rx460_olx.mkv"\
})

configs["episodes"].append(\
{ "title": "only if gaming on the side ",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "07:55.5" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : "GTX1050_PioneerGame_2026_08_02_17_16_08_861.mp4"\
})

configs["episodes"].append(\
{ "title": "GTX 670",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "08:05.2" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_GTX670_inGrass_barred.mp4"},\
})

configs["episodes"].append(\
{ "title": "bye",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "08:14.4" ),  "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file":"breel_GTX1050_inGrass_barred.mp4"},\
})

configs["backgroundTrack"] = { "audioTracks" : [ \
{"file" : "Bliss Of Heaven - SOMM [Audio Library Release]-Free Copyright-safe Music.mp3", "timestamps" : ("00:20", None ), "destinationTimestamp" : {"title" : configs["episodes"][0]["title"], "until" : "Marvel Rivals"}}, \
{"file" : "Far Far Away - Ferco _ Free Background Music _ Audio Library Release.mp3", "timestamps" : ("00:33", None ), "destinationTimestamp" : {"title" : "Marvel Rivals", "until" : "Apex - both"}}, \
{"file" : "Ferco - Inquisitiveness.ogg", "timestamps" : ("01:01", None ), "destinationTimestamp" : {"title" : "Apex - both", "until" : "The Finals"}}, \
{"file" : "Far Far Away - Ferco _ Free Background Music _ Audio Library Release.mp3", "timestamps" : ("00:33", None ), "destinationTimestamp" : {"title" : "The Finals", "until" : "Conclusions"}}, \
{"file" : "Inspired - MaikonMusic  Free Background Music  Audio Library Release.mp3", "timestamps" : ("00:10", None ), "destinationTimestamp" : {"title" : "Conclusions", "until" : "EOF"}} ] , "volume" : 0.038 }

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

