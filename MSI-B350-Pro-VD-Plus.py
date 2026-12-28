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
{ "title": "There is an elephant in the room",\
"audio" : {"timestamps" : ("00:00", "00:12.4" ), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-Overview.MP4"},\
})

configs["episodes"].append(\
{ "title": "The VRMs",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "00:19.8"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-VRM.MP4"},\
})

configs["episodes"].append(\
{ "title": "vcore topo",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "00:23.9"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI_B350M_ProVdPlus_VRM_Core.mp4", "start" : "00:07"},\
})

configs["episodes"].append(\
{ "title": "soc topo",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "00:39.6"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-VRM.MP4"},\
"overlay" : { "image" : {"file" : "soc.png" } }, \
})

configs["episodes"].append(\
{ "title": "2 DIMM slots",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "00:51"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-DIMMs.MP4"},\
})

# # # elephant in the room
configs["episodes"].append(\
{ "title": "Expansion slots, ports and headers",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:00.6"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-Slots.MP4"},\
})

## again, overview - ish
configs["episodes"].append(\
{ "title": "SATA",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:07.7"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-SATA.MP4"},\
})

configs["episodes"].append(\
{ "title": "2 SATA above x16",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:11.3"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-SATA.MP4"},\
"overlay" : { "image" : {"file" : "sata-above.png" } }, \
}) 

configs["episodes"].append(\
{ "title": "2 SATA bottomedge",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:14.3"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-SATA.MP4"},\
"overlay" : { "image" : {"file" : "sata-below.png" } }, \
}) 

configs["episodes"].append(\
{ "title": "weird taste in mobos",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:22.4"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-Overview.MP4"},\
}) 


##Needs overlays:s:
configs["episodes"].append(\
{ "title": "GPU slot",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:34.3"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-Slots.MP4"},\
})

##Needs overlays:s:
configs["episodes"].append(\
{ "title": "x1 slots covered by GPU",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:44.1"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "1xslot_vs_GPU.mp4"},\
"overlay" : { "image" : {"file" : "1xslot_vs_GPU.png" } }, \
})

# overlays, overlays ... 
configs["episodes"].append(\
{ "title": "Pins intro",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:48"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-Pins.MP4"},\
})

configs["episodes"].append(\
{ "title": "JCOMs",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:52.5"), "volume" : 0.999, "padAudio" : 0.05, "file" : "extraPrimeB350M-A.ogg" },\
"video" : {"file" : "MSI-B350mProVD-Plus-Pins.MP4"},\
"overlay" : { "image" : {"file" : "jcom.png" } }, \
})

configs["episodes"].append(\
{ "title": "TPM pins",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "01:57.7"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-Pins.MP4"},\
"overlay" : { "image" : {"file" : "tpm.png" } }, \
})

configs["episodes"].append(\
{ "title": "JCI",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "02:03.8"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-Pins.MP4"},\
"overlay" : { "image" : {"file" : "jci.png" } }, \
})

configs["episodes"].append(\
{ "title": "RGB",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "02:12.8"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-Pins.MP4"},\
"overlay" : { "image" : {"file" : "rgb.png" } }, \
})

configs["episodes"].append(\
{ "title": "USB2",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "02:19.5"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-Pins.MP4"},\
"overlay" : { "image" : {"file" : "usb2.png" } }, \
})

configs["episodes"].append(\
{ "title": "and USB3",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "02:24.8"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-Pins2.MP4"},\
"overlay" : { "image" : {"file" : "usb3.png" } }, \
})

## REDO REDO
configs["episodes"].append(\
{ "title": "front panel",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "02:31.5"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-Pins2.MP4"},\
"overlay" : { "image" : {"file" : "front-panel.png" } }, \
})

## REDO REDO
configs["episodes"].append(\
{ "title": "JBAT",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "02:38.2"), "volume" : 0.999, "padAudio" : 0.05},\
"video" : {"file" : "MSI-B350mProVD-Plus-SPI_JBAT.MP4"},\
"overlay" : { "image" : {"file" : "jbat.png" } }, \
})

##Needs overlays::##Needs overlays::##Needs overlays::##Needs overlays::
configs["episodes"].append(\
{ "title": "SPI header",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "02:46.2"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-SPI_JBAT.MP4"},\
"overlay" : { "image" : {"file" : "spi.png" } }, \
})

#just the rear io reel
configs["episodes"].append(\
{ "title": "Rear IO",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "02:52"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-IO.MP4"},\
"isChapter" : False,\
})

configs["episodes"].append(\
{ "title": "PS2",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "02:58.2"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-IO.MP4"},\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "ps2.png" } }, \
}) # maybe an overlay with the DVI-D to HDMI adapter?


configs["episodes"].append(\
{ "title": "DVI ro HDMI adapter overlayed",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "03:04.9"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-IO.MP4"},\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "dvi.png" } }, \
}) # maybe an overlay with the DVI-D to HDMI adapter?

configs["episodes"].append(\
{ "title": "VGA",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "03:10.7"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-IO.MP4"},\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "vga.png" } }, \
})

configs["episodes"].append(\
{ "title": "usb and lan",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "03:13.9"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-IO.MP4"},\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "lan-usb.png" } }, \
})

configs["episodes"].append(\
{ "title": "audio interface",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "03:20.5"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-IO.MP4"},\
"isChapter" : False,\
"overlay" : { "image" : {"file" : "audio.png" } }, \
})


configs["episodes"].append(\
{ "title": "Audio sample",\
"isChapter" : False,\
"audio" : {"timestamps" : ("03:08.5", "03:20.5" ), "volume" : 0.001, "padAudio" : 0.05 },\
"video" : {"file" : "B350M-Pro-VD-Plus-audio.mkv"},\
})

# EC spi chip first
configs["episodes"].append(\
{ "title": "The BIOS setup utility",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "03:30.6"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MsiB350-Pro-VdPlus_BIOS_first.MP4"},\
}) # list of bios

configs["episodes"].append(\
{ "title": "BIOS advanced, CPU freq",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "03:38"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MsiB350-Pro-VdPlus_BIOS_CoreFreq.MP4"},\
})

configs["episodes"].append(\
{ "title": "CPU voltage",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "03:49.3"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MsiB350-Pro-VdPlus_BIOS_CoreVoltage.MP4"},\
})

configs["episodes"].append(\
{ "title": "XMP",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "03:57"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MsiB350-Pro-VdPlus_BIOS_Xmp.MP4"},\
})

configs["episodes"].append(\
{ "title": "Mem subtimings",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "04:09.3"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MsiB350-Pro-VdPlus_BIOS_RamTimings.MP4"},\
})

configs["episodes"].append(\
{ "title": "pins JBAT again",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "04:16.1"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-SPI_JBAT.MP4"},\
"overlay" : { "image" : {"file" : "jbat.png" } }, \
})

configs["episodes"].append(\
{ "title": "OC profiles",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "04:24.2"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MsiB350-Pro-VdPlus_BIOS_OcProfiles.MP4"},\
})

configs["episodes"].append(\
{ "title": "rebar",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "04:30.6"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MsiB350-Pro-VdPlus_BIOS_Rebar.MP4"},\
})

configs["episodes"].append(\
{ "title": "TPM",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "04:37.6"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MsiB350-Pro-VdPlus_BIOS_Tpm.MP4"},\
})

configs["episodes"].append(\
{ "title": "Fans types",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "04:45.3"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MsiB350-Pro-VdPlus_BIOS_FanTypesAndCurve.MP4", "start" : "00:02"},\
})

configs["episodes"].append(\
{ "title": "ICE-400",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "04:51.3"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "AigoICE400SE.mp4"},\
})

configs["episodes"].append(\
{ "title": "fan curves",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "05:00"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MsiB350-Pro-VdPlus_BIOS_FanTypesAndCurve.MP4", "start" : "00:17"},\
})

configs["episodes"].append(\
{ "title": "old fan curves editor",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "05:06.7"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MsiB350-Pro-VdPlus_BIOS_FanCurve.MP4", "start" : "00:10"},\
})

configs["episodes"].append(\
{ "title": "r5 3600 or 5600 or",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "05:13.5"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "fan_curve_editor_ryzens.mp4"},\
})

configs["episodes"].append(\
{ "title": "old fan curves editor again",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "05:16.5"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MsiB350-Pro-VdPlus_BIOS_FanCurve.MP4"},\
})

configs["episodes"].append(\
{ "title": "old OC profiles",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "05:22.2"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MsiB350-Pro-VdPlus_BIOS_OcProfiles2.MP4"},\
})

configs["episodes"].append(\
{ "title": "old OC profiles with overlays of what was deleted",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "05:27.4"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MsiB350-Pro-VdPlus_BIOS_OcProfiles2.MP4", "start" : "00:03"},\
})

# use the overview, maybe side by side with breel fof new CPUs
configs["episodes"].append(\
{ "title": "Conclusions",\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "05:39.1"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "overview_and_ryzens.mp4"},\
})

configs["episodes"].append(\
{ "title": "overview again",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "05:51.5"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-Overview.MP4"},\
})


configs["episodes"].append(\
{ "title": "SIDE BY SIDE WITH ASROCK",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "05:57.7"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "asrock_vs_MsiB350mProVdPlus.mp4"},\
})

configs["episodes"].append(\
{ "title": "SATA ssd",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "06:02.4"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "R7_2700_testSystemComplete.mp4"},\
})

configs["episodes"].append(\
{ "title": "ssd prices",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "06:06.9"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "SSD_prices.mkv"},\
})

configs["episodes"].append(\
{ "title": "has heatsinks",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "06:12"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-VRM.MP4"},\
})

configs["episodes"].append(\
{ "title": "CPU cooler tower vs wraith",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "06:23"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "breel_3_vs_4pin_cooler_barred.mp4"},\
})

configs["episodes"].append(\
{ "title": "lowball",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "06:31.5"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-Overview.MP4"},\
})

configs["episodes"].append(\
{ "title": "the A300M board",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "06:40.3"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "Asrock_A300M-STX_overview.MP4"},\
})

configs["episodes"].append(\
{ "title": "IH81 board",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "06:51.2"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "Lenovo-IH61M-1.0_overview.MP4"},\
})

configs["episodes"].append(\
{ "title": "Bye",\
"isChapter" : False,\
"audio" : {"timestamps" : (scriptedvided.nextTS(configs), "06:59.8"), "volume" : 0.999, "padAudio" : 0.05 },\
"video" : {"file" : "MSI-B350mProVD-Plus-Overview.MP4"},\
})

configs["backgroundTrack"] = { "audioTracks" : [ \
{"file" : "Bliss Of Heaven - SOMM [Audio Library Release]-Free Copyright-safe Music.mp3", "timestamps" : ("00:20", None ), "destinationTimestamp" : {"title" : configs["episodes"][0]["title"], "until" : "The VRMs"}}, \
{"file" : "Far Far Away - Ferco _ Free Background Music _ Audio Library Release.mp3", "timestamps" : ("00:33", None ), "destinationTimestamp" : {"title" : "The VRMs", "until" : "Audio sample"}}, \
{"file" : "Ferco - Inquisitiveness.ogg", "timestamps" : ("01:01", None ), "destinationTimestamp" : {"title" : "The BIOS setup utility", "until" : "Conclusions"}}, \
{"file" : "Inspired - MaikonMusic  Free Background Music  Audio Library Release.mp3", "timestamps" : ("00:00", None ), "destinationTimestamp" : {"title" : "Conclusions", "until" : "EOF"}}, \
], "volume" : 0.035 }

# scriptedvided.makeVideoForEpisode([x for x in configs["episodes"] if x["title"] == "USB"][0], configs)

scriptedvided.makeVideo(configs)

