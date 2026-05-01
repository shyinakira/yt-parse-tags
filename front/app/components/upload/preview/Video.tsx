import { ThreeDot } from "react-loading-indicators"

export default function Video( { loading, key, video, image } : { loading: boolean, key: string, video: File | null , image: File | null } ) {
    if (loading) {
        return (
            <>
            <div className="w-full h-full flex items-center justify-center bg-white">
                <ThreeDot color="#adc3d4" size="small" />
            </div>
            </>
        )
    }
    if (video) {
        return (
            <>
            <video className="w-full h-full object-contain" controls>
                <source 
                    src={URL.createObjectURL(video)} 
                    type="video/mp4"
                />
            </video>
            </>
        )
    }
    if (image) {
        return (
            <>
                <img 
                    src={URL.createObjectURL(image)} 
                    className="w-full h-full object-contain"
                />
            </>
        )
    }
    return null

}