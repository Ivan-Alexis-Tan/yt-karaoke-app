"use server";

import { BASE_URL } from "../core/core";

export async function getRandomVideos(videos_per_page: number = 15, limit: number = 30): Promise<VideoListResponse> {
    const params = new URLSearchParams
    params.append("videos_per_page", String(videos_per_page))
    params.append("limit", String(limit))

    const fetched = await fetch(`${BASE_URL}/videos/random?${params.toString()}`)
    return await fetched.json()

}

export async function cacheToHistory(videoId: string, authId: CurrentUserResponse["auth_id"]| null) {
    await fetch(`${BASE_URL}/videos/${videoId}/history?auth_id=${authId ?? null}`,
        {
            headers: { "Content-Type": "application/json" },
            method: "POST",
        }
    )
}

export async function getVideo(videoId: string) {
    const fetched = await fetch(`${BASE_URL}/videos/${videoId}`)

    if (!fetched.ok) {
        const body = await fetched.text()
        throw new Error(`banVideo failed: ${fetched.status} ${body.slice(0, 300)}`)
    }

    return await fetched.json()
}

// Search Video Fetchers
export async function searchVideosLocal(query: string): Promise<VideoListResponse> {
    const params = new URLSearchParams({ query }) 
    const fetched = await fetch(`${BASE_URL}/videos/local?${params.toString()}`)
    return await fetched.json()
}

export async function searchVideosOnline(query: string): Promise<VideoListResponse> {
    const params = new URLSearchParams({ query }) 
    const fetched = await fetch(`${BASE_URL}/youtube/search?${params.toString()}`)
    return await fetched.json()
}