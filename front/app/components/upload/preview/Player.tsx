import type { ReactElement } from "react";
import { isValidElement } from "react";

interface VideoProps {
    video?: File | null;
    image?: File | null;
}

export default function Player( { children } : { children : ReactElement<VideoProps> } ) {
    return(
        isValidElement(children) && (children.props?.video || children.props?.image) ? (
            <> 
                <div className="w-150 h-75 border-1 border-pale rounded-xl mb-6 overflow-hidden bg-black">
                    {children}
                </div>
            </>
        ) : (
            <>
                <div className="w-150 h-75 border-1 border-pale rounded-xl mb-6 overflow-hidden">
                    {children}
                </div>
            </>
        )
    )
}