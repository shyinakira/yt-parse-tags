import { API_URL } from "~/lib/api";
export default function Auth() {
    return (
        <>
            <div class="h-screen w-full flex justify-center">
                <button 
                    type="submit" 
                    className="place-self-center items-self-center flex flex-row items-center px-6 py-1.5 border-1 border-pale rounded-md shadow-[5px_6px_10px_rgba(0,0,0,0.25)] cursor-pointer duration-300 hover:opacity-80 hover:shadow-[5px_6px_10px_rgba(0,0,0,0.2)] active:ring-2 active:ring-offset-1 active:ring-pale active:shadow-[5px_6px_10px_rgba(0,0,0,0)]"
                    onClick={ async () => window.location.href = `${API_URL}/authorize` }
                >
                    <p className="font-solata font-semibold text-black font-lg mr-6">Auth</p>
                    <img className="size-8" src="public/youtube_logo.svg" />
                </button>
            </div>
        </>
    );
    
  }