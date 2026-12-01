"use client"

// Next.js
import { Suspense, use } from "react"

// Type
import { MainPlayerProps } from "./MainPlayer"

// Components
import BanIcon from "@/src/svgs/BanIcon"
import RequestBanIcon from "@/src/svgs/RequestBanIcon"

export default function BanVideoBtn({ currentUser, openPopupFn }: {
    currentUser: MainPlayerProps["currentUser"]
    openPopupFn: (windowId: string) => any
}) {
    // Suspense Wrapper for the Ban Video Button component
    return (
        <Suspense fallback={
            <button disabled
                className={`px-1 text-(--gray-clr) hover:cursor-default!`}
            >
                <BanIcon className="w-7 h-7" />
                Ban
            </button>
        }>
            {currentUser 
                && <BanVideoBtnContents currUserPromise={currentUser} openPopupFn={openPopupFn} />
            }
        </Suspense>
    )
}

const BanVideoBtnContents = ({ currUserPromise, openPopupFn }: {
    currUserPromise: Promise<CurrentUserResponse>
    openPopupFn: (windowId: string) => any
}) => {
    // Function: The ban video button contents
    
    const user = use(currUserPromise)

    if (!user) return null

    return (
        <button
            className={`px-1 border border-background rounded hover:text-(--red-clr) whitespace-nowrap`}
            title={user?.role === "admin" ? "Ban channel" : "Send ban request"}
            onClick={() => openPopupFn("banPopup")}
        >
            {user?.role === "admin"
                ? <BanIcon className="w-7 h-7" />
                : <RequestBanIcon className="w-7 h-7" />
            }
            Ban
        </button>
    )
}