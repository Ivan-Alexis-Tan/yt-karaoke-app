"use client";

// Next.js
import { useEffect } from "react";

// helper functions, etc.
import { cacheToHistory } from "@/src/api/videosApi";
import { RECORD_TO_HISTORY } from "@/src/core/core";

type KaraokePlayerProps = {
    videoId: string
    className?: string
}

export default function KaraokePlayer({ videoId, className }: KaraokePlayerProps) {
    console.log("KaraokePlayer component has mounted.")

    useEffect(() => {
        console.log("RECORD_TO_HISTORY =", RECORD_TO_HISTORY)
        if (RECORD_TO_HISTORY === "TRUE") {
            console.log("Recording to history...")
            cacheToHistory(videoId)
            console.log(`video ${videoId} successfully recorded to the history.`)
        };
    }, [videoId])

    return (
        <div className={`${className ?? ""}`}>
            <iframe src={`https://www.youtube.com/embed/${videoId}?autoplay=1&rel=0`}
                allow="autoplay"
                allowFullScreen
                className="max-h-130 w-full aspect-video"
            ></iframe>
        </div>
    )
}