import scriptedvided
import sv_ffutils

configs = { "defaultAudioFile" : "MSI-B350M-Pro VD Plus.ogg",\
"mediaFolder" : "F:\\Videos\\MSI-B350-Pro-VD-Plus", \
"stockFolder" : "F:\\Videos\\stock",\
"benchmarkFile" : "not needed",\
"outputFolder" : "F:\\Videos\\MSI-B350-Pro-VD-Plus\\output", \
"outputFile" : "MSI-B350-Pro-VD-Plus.mp4", \
"textOpts" : {"fontcolor" : "White", "boxcolor" : "#80000080"},\
"episodes" : [],\
"youtube" : {"title" : "", \
"description" : '''   ''',\
"links" : '''
Track: Bliss Of Heaven - SOMM [Audio Library Release]
Music provided by Audio Library Plus
Watch: https://www.youtube.com/watch?v=JQ6mKeQLZak&t=0s
Free Download / Stream: https://alplus.io/blisss-heaven

Track: Far Far Away - Ferco [Audio Library Release]
Music provided by Audio Library Plus
Watch: https://www.youtube.com/watch?v=SrkQ3K1umlc&t=0s 
Free Download / Stream: https://alplus.io/far-far-away

Ferco - Lake Of The Honesty
Creative Commons - Attribution 3.0 Unported (CC BY 3.0)
Free Download: hypeddit.com/lo55nr
Video: https://www.youtube.com/watch?v=LMQEm8PVnpc&t=0s

Ferco - Inquisitiveness
Creative Commons - Attribution 3.0 Unported (CC BY 3.0)
Free Download: https://hypeddit.com/mlsvxq
Streams: https://share.amuse.io/track/ferco-inquisitiveness
Video: https://www.youtube.com/watch?v=dhJdmwLWtFM&t=0s

Track: Inspired - MaikonMusic [Audio Library Release]
Music provided by Audio Library Plus
Watch: https://www.youtube.com/watch?v=RUkdTkk_52o&t=0s
Free Download / Stream: https://alplus.io/inspired

''', \
"tags" : "",\
"language" : "EN", \
"Caption certification" : "None",\
"recording date" : None,\
"video location" : None, \
"category" : "Gaming", \
"subtitles" : None, \
"endscreen" : None, \
"cards" : None, \
}\
}

#"isChapter" : False, \
# \"video\" *: *\{ *\"file\" *: *\".*\" *\}

####################### intro ###############################

configs["episodes"].append(\
{ "title": "Middle ground ... tease?",\
"audio" : {"timestamps" : ("00:00", "" ), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "The VRMs",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "vcore topo",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
"overlay" : { "image" : {"file" : "vcore.png" } }, \
})

configs["episodes"].append(\
{ "title": "soc topo",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
"overlay" : { "image" : {"file" : "soc.png" } }, \
})

configs["episodes"].append(\
{ "title": "2 DIMM slots",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

# # # elephant in the room
configs["episodes"].append(\
{ "title": "Expansion slots, ports and headers",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

## again, overview - ish
configs["episodes"].append(\
{ "title": "SATA",\
"isChapter" : False,\
"audio" : {"timestamps" : ("01:29.9", "01:36.1"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})


configs["episodes"].append(\
{ "title": "2 SATA above x16",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
}) 

configs["episodes"].append(\
{ "title": "2 SATA bottomedge",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
}) 

configs["episodes"].append(\
{ "title": "weird taste in mobos",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
}) 


##Needs overlays:s:
configs["episodes"].append(\
{ "title": "GPU slot",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
"overlay" : { "image" : {"file" : "pciex16.png" } }, \
})

##Needs overlays:s:
configs["episodes"].append(\
{ "title": "x1 slots covered by GPU",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
"overlay" : { "image" : {"file" : "pciex1.png" } }, \
})

# overlays, overlays ... 
configs["episodes"].append(\
{ "title": "Pins intro",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "JCOMs",\
"isChapter" : False,\
"audio" : {"timestamps" : ("00:16", "00:23"), "volume" : 0.999, "padAudio" : 0.05, "file" : "extraPrimeB350M-A.ogg" },\
"video" : {"file" : ""},\
"overlay" : { "image" : {"file" : "jcom.png" } }, \
})

configs["episodes"].append(\
{ "title": "TPM pins",\
"isChapter" : False,\
"audio" : {"timestamps" : ("02:20", "02:25.6"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
"overlay" : { "image" : {"file" : "tpm.png" } }, \
})

configs["episodes"].append(\
{ "title": "JCI",\
"isChapter" : False,\
"audio" : {"timestamps" : ("02:20", "02:25.6"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
"overlay" : { "image" : {"file" : "jci.png" } }, \
})

configs["episodes"].append(\
{ "title": "RGB",\
"isChapter" : False,\
"audio" : {"timestamps" : ("02:20", "02:25.6"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
"overlay" : { "image" : {"file" : "rgb.png" } }, \
})

configs["episodes"].append(\
{ "title": "USB2",\
"isChapter" : False,\
"audio" : {"timestamps" : ("02:20", "02:25.6"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
"overlay" : { "image" : {"file" : "usb2.png" } }, \
})

configs["episodes"].append(\
{ "title": "and USB3",\
"isChapter" : False,\
"audio" : {"timestamps" : ("02:20", "02:25.6"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
"overlay" : { "image" : {"file" : "usb3.png" } }, \
})

## REDO REDO
configs["episodes"].append(\
{ "title": "front panel",\
"isChapter" : False,\
"audio" : {"timestamps" : ("00:23", "00:30.7"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
"overlay" : { "image" : {"file" : "front-panel.png" } }, \
})

## REDO REDO
configs["episodes"].append(\
{ "title": "JBAT",\
"isChapter" : False,\
"audio" : {"timestamps" : ("00:30.7", "00:36.5"), "volume" : 0.999, "padAudio" : 0.05},\
"video" : {"file" : ""},\
"overlay" : { "image" : {"file" : "rgb.png" } }, \
})

##Needs overlays::##Needs overlays::##Needs overlays::##Needs overlays::
configs["episodes"].append(\
{ "title": "SPI header",\
"isChapter" : False,\
"audio" : {"timestamps" : ("02:40.9", "02:53"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
"overlay" : { "image" : {"file" : "spi.png" } }, \
})

#just the rear io reel
configs["episodes"].append(\
{ "title": "Rear IO",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
"isChapter" : False,\
})

configs["episodes"].append(\
{ "title": "DVI ro HDMI adapter overlayed",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
"isChapter" : False,\
}) # maybe an overlay with the DVI-D to HDMI adapter?


configs["episodes"].append(\
{ "title": "Audio sample",\
"isChapter" : False,\
"audio" : {"timestamps" : ("", "" ), "volume" : 0.001, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

# EC spi chip first
configs["episodes"].append(\
{ "title": "The BIOS setup utility",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
}) # list of bios

configs["episodes"].append(\
{ "title": "BIOS advanced, CPU freq",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "CPU voltage",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "XMP",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "Mem subtimings",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "pins JBAT again",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "OC profiles",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})


configs["episodes"].append(\
{ "title": "rebar",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "TPM",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})


configs["episodes"].append(\
{ "title": "Fans types",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 ,  "file" : "extraPrimeB350M-A.ogg"},\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "ICE-400",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 ,  "file" : "extraPrimeB350M-A.ogg"},\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "fan curves",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "old fan curves editor",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "old OC profiles",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

# use the overview
configs["episodes"].append(\
{ "title": "Conclusions",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})


configs["episodes"].append(\
{ "title": "does have heatsink",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "no m2 try lowballing",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "the A300M board",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "IH81 board",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["episodes"].append(\
{ "title": "Bye",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), ""), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : ""},\
})

configs["backgroundTrack"] = { "audioTracks" : [ \
{"file" : "Bliss Of Heaven - SOMM [Audio Library Release]-Free Copyright-safe Music.mp3", "timestamps" : ("00:20", None ), "destinationTimestamp" : {"title" : configs["episodes"][0]["title"], "until" : "The VRMs"}}, \
{"file" : "Far Far Away - Ferco _ Free Background Music _ Audio Library Release.mp3", "timestamps" : ("00:33", None ), "destinationTimestamp" : {"title" : "The VRMs", "until" : "Audio sample"}}, \
{"file" : "Ferco - Inquisitiveness.ogg", "timestamps" : ("01:01", None ), "destinationTimestamp" : {"title" : "The BIOS setup utility", "until" : "Conclusions"}}, \
{"file" : "Inspired - MaikonMusic  Free Background Music  Audio Library Release.mp3", "timestamps" : ("00:00", None ), "destinationTimestamp" : {"title" : "Conclusions", "until" : "EOF"}}, \
], "volume" : 0.035 }

# scriptedvided.makeVideoForEpisode([x for x in configs["episodes"] if x["title"] == "USB"][0], configs)

scriptedvided.makeVideo(configs)

