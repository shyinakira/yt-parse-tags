import Player from "./preview/Player";
import Video from "./preview/Video";
import Audio from "./preview/Audio";
import { API_URL } from "~/lib/api";
import { useEffect, useState } from 'react'

export default function Preview({ title, video, setVideo }: { title: string, video: File | null, setVideo: (video: File) => void }) {

    const [image, setImage] = useState<File | null>(null)
    const [audio, setAudio] = useState<File | null>(null)
    const [loading, setLoading] = useState(false)

    useEffect(() => {
        const createVideo = async () => {
            if (image && audio) {
                setLoading(true)
                const formData = new FormData()
                formData.append('image', image)
                formData.append('audio', audio)
                const res = await fetch(`${API_URL}/create_video`, {
                    method: "POST",
                    body: formData,
                    credentials: "include"
                }).then(res => res.blob())
                setVideo(new File([res], "video.mp4", { type: "video/mp4" }))
                setLoading(false)
            }
        }
        createVideo()
    }, [image, audio])

    return(
        <>
            <div className="flex flex-col">
                <Player>
                    <Video
                        loading = { loading }
                        key={`${video?.name}-${video?.lastModified}`} 
                        video={ video } 
                        image={ image } 
                    />
                </Player>
                <div className="font-solata text-xl text-black mb-6">
                    {title}
                </div>
                <div className="flex flex-row justify-around items-start">
                    <div className="relative">
                        <label className="relative font-solata font-semibold text-lg px-7 py-3 border-1 border-pale rounded-md shadow-[5px_6px_10px_rgba(0,0,0,0.25)] cursor-pointer hover:opacity-80 hover:shadow-[5px_6px_10px_rgba(0,0,0,0.2)] transition-opacity duration-300 active:ring-2 active:ring-offset-1 active:ring-pale active:shadow-[5px_6px_10px_rgba(0,0,0,0)]" htmlFor="audio-upload">
                            +Audio
                            <input 
                                id="audio-upload"
                                type="file"
                                accept=".mp3, .wav"
                                placeholder="Audio"
                                hidden
                                onChange={ e => {
                                    const files = e.target?.files
                                    if (files && files.length > 0) {
                                        setAudio(files[0])
                                    } else {
                                        alert("audio loading error")
                                    }
                            }}/>
                        </label>
                        { audio  ? <Audio audio={audio} /> : null }
                    </div>
                    <div className="relative">
                        <label className="font-solata font-semibold text-lg px-7 py-3 border-1 border-pale rounded-md shadow-[5px_6px_10px_rgba(0,0,0,0.25)] cursor-pointer hover:opacity-80 hover:shadow-[5px_6px_10px_rgba(0,0,0,0.2)] transition-opacity duration-300 active:ring-2 active:ring-offset-1 active:ring-pale active:shadow-[5px_6px_10px_rgba(0,0,0,0)]" htmlFor="image-upload">
                            +Image
                            <input 
                                id="image-upload"
                                type="file"
                                accept=".jpg, .jpeg, .png"
                                placeholder="Image"
                                className="px-7 py-1.5 border-1 border-pale rounded-md shadow-[5px_6px_10px_rgba(0,0,0,0.25)] cursor-pointer"
                                hidden
                                onChange={ e => {
                                    const files = e.target?.files
                                    if (files) {
                                        console.log(files[0])
                                        setImage(files[0])
                                    } else {
                                        alert("image loading error")
                                    }
                                }}/>
                        </label>
                    </div>
                </div>
            </div>
        </>
    )
}