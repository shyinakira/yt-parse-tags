import { useEffect, useState } from "react";

export default function Audio({ audio }: { audio: File }) {
  const [duration, setDuration] = useState<number | null>(null);

  useEffect(() => {
    const audioElement = document.createElement("audio");
    const url = URL.createObjectURL(audio);

    audioElement.src = url;

    audioElement.addEventListener("loadedmetadata", () => {
      setDuration(audioElement.duration);
      URL.revokeObjectURL(url);
    });

    return () => {
      URL.revokeObjectURL(url);
    };
  }, [audio]);

  const formatDuration = (seconds: number) => {
    const mins = Math.floor(seconds / 60);
    const secs = Math.floor(seconds % 60);
    return `${mins}:${secs.toString().padStart(2, "0")}`;
  };

  return (
    <div className="absolute top-3 left-0 self-start min-w-50 px-2 py-2 flex flex-col justify-start items-start mt-6">
      <p className="font-solata font-regular text-sm">{audio.name}</p>
      <p className="font-solata font-regular text-sm">
        {duration ? formatDuration(duration) : "Загрузка..."}
      </p>
    </div>
  );
}