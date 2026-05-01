import PublishButton from "./PublishButton"
import SuggestedTags from "./SuggestedTags"
import { useEffect } from "react"
import { useState } from "react"
import { API_URL } from "~/lib/api"


export default function VideoInfo({ title, onTitleChange }: { title: string, onTitleChange: (newTitle: string) => void }) {

    const [tags, setTags] = useState("")
    const [stringTags, setStringTags] = useState("")

    useEffect(() => {
        const getTags = setTimeout(async () => {
        
            const res = await fetch(`${API_URL}/get_tags?q=${title}`, {
                    credentials: "include"
                }   
            )
            const data = await res.json()
            setTags(data.tags)
            // setTags("first tag, second tag, third tag, first tag, second tag, third tag, first tag, second tag, third tag")
            console.log(tags)
        }, 500)
        if (title != "") {
            return () => { clearTimeout(getTags) }  
        } else {
            return () => { setTags("") }
        }
    }, [title])
    
    return (
        <>
            <div className="grid grid-cols-3 gap-4 items-end w-130">
                <input 
                    type="text"
                    name="title" 
                    placeholder="Title..." 
                    className="col-span-3 w-full py-2 px-5 border-pale border-1 rounded-md font-solata font-regular shadow-[5px_6px_10px_rgba(0,0,0,0.25)]" 
                    value={title}
                    onChange={(e) => onTitleChange(e.target.value)}
                />
                <div className="col-span-3">
                    <p className="self-start font-solata text-black text-base">Description</p>
                    <textarea 
                        className="w-full py-2 px-2 border-pale border-1 rounded-md font-solata font-regular shadow-[5px_6px_10px_rgba(0,0,0,0.25)] h-30 resize-none"
                        name="description"
                    />
                </div>
                <div className="col-span-3">
                    <p className="self-start font-solata text-black text-base">Tags</p>
                    <textarea 
                        className="w-full py-2 px-2 border-pale border-1 rounded-md font-solata font-regular shadow-[5px_6px_10px_rgba(0,0,0,0.25)] h-30 resize-none"
                        name="tags"
                        onChange={(e) => setStringTags(e.target.value)}
                        value={stringTags}
                    />
                </div>
                <div className="col-span-1 flex flex-row">
                    <p className="self-start font-solata text-black text-base mr-3">Upload private</p>
                    <input type="checkbox" name="private_status" />
                </div>
                <div className="col-span-3 grid grid-cols-3 grid-rows-3">
                    <PublishButton />
                    {tags != "" && tags != undefined ? <SuggestedTags tags={tags} setStringTags={setStringTags} /> : null}
                </div>
            </div>
        </>
    )
}