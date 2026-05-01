export default function PublishButton() {
    return (
        <button 
            type="submit" 
            className="col-start-3 row-start-1 justify-self-end flex flex-row items-center px-6 py-1.5 border-1 border-pale rounded-md shadow-[5px_6px_10px_rgba(0,0,0,0.25)] cursor-pointer duration-300 hover:opacity-80 hover:shadow-[5px_6px_10px_rgba(0,0,0,0.2)] active:ring-2 active:ring-offset-1 active:ring-pale active:shadow-[5px_6px_10px_rgba(0,0,0,0)]"
        >
            <p className="font-solata font-semibold text-black font-lg mr-6">Upload</p>
            <img className="size-8" src="public/youtube_logo.svg" />
        </button>
    )
}