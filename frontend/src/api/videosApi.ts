"use server";

import { BASE_URL } from "../core/core";

export async function getRandomVideos(videos_per_page: number = 15, limit: number = 30): Promise<VideoListResponse> {
    const params = new URLSearchParams
    params.append("videos_per_page", String(videos_per_page))
    params.append("limit", String(limit))

    const fetched = await fetch(`${BASE_URL}/videos/random?${params.toString()}`)
    return await fetched.json()

}

export async function postToHistory(videoId: string, authId: CurrentUserResponse["auth_id"] | null) {
    const params = {
        video_id: videoId,
        auth_id: authId ?? null,
    }

    const res = await fetch(`${BASE_URL}/history`,
        {
            headers: { "Content-Type": "application/json" },
            method: "POST",
            body: JSON.stringify(params),
        }
    )

    if (!res.ok) {
        const body = await res.text()
        throw new Error(`banVideo failed: ${res.status} ${body.slice(0, 300)}`)
    }

    return await res.json()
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