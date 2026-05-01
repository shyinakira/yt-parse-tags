import Header from "~/components/Header";
import Footer from "~/components/Footer";
import type { Route } from "./+types/home";
import VideoInfo from "~/components/upload/VideoInfo"
import Preview from "~/components/upload/Preview";
import { useState } from "react";
import { API_URL } from "~/lib/api";

export function meta({}: Route.MetaArgs) {
  return [
    { title: "Upload video" },
    { name: "description", content: "Upload video" },
  ];
}


export default function Home() {
  const [title, setTitle] = useState("");
  const [video, setVideo] = useState<File | null>(null)

  async function uploadVideo(formData: FormData) {
    
    if (video) {
      formData.append("video", video)
    }

    try {
      const res = await fetch(`${API_URL}/upload_video`, {
        method: "POST",
        body: formData,
        credentials: "include",
      })
      .then(response => response.json())
      .catch(error => console.error(error))

      if (res.ok) {
        alert("Video uploaded successfully")
      }
      } catch (error) {
        console.error(error)
    }
  }
  return (
    <>
        <Header />
        <main className="flex flex-row justify-center items-center h-[84vh]">
            <form className="w-[70vw] flex flex-row justify-around items-start" action={uploadVideo}>
              <Preview title={title} video={video} setVideo={setVideo} />
              <VideoInfo title={title} onTitleChange={(newTitle: string) => setTitle(newTitle)} />
            </form>
        </main>
        <Footer />
    </>
    );
}
