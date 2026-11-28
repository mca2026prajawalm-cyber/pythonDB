

from fastapi import APIRouter, HTTPException, status

from app.models.menu import MenuItemCreate, MenuItemUpdate
from app.storage.json_storage import load_menu, save_menu


router = APIRouter(
    prefix="/menu",
    tags=["Menu Management"]
)


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_menu_item(item: MenuItemCreate):
    menu = load_menu()

    if any(existing["item_id"] == item.item_id for existing in menu):
        raise HTTPException(
            status_code=409,
            detail="Menu item ID already exists."
        )

    new_item = item.model_dump(mode="json")
    menu.append(new_item)
    save_menu(menu)

    return {
        "message": "Menu item created successfully",
        "item": new_item
    }


@router.get("/")
def get_all_menu_items():
    return load_menu()


@router.get("/{item_id}")
def get_menu_item(item_id: str):
    menu = load_menu()

    for item in menu:
        if item["item_id"] == item_id:
            return item

    raise HTTPException(
        status_code=404,
        detail="Menu item not found."
    )


@router.put("/{item_id}")
def update_menu_item(item_id: str, updated_item: MenuItemUpdate):
    menu = load_menu()

    for item in menu:
        if item["item_id"] == item_id:

            updates = updated_item.model_dump(
                exclude_unset=True,
                mode="json"
            )

            if not updates:
                raise HTTPException(
                    status_code=400,
                    detail="No update fields provided."
                )

            if any(value is None for value in updates.values()):
                raise HTTPException(
                    status_code=422,
                    detail="Update fields cannot be null."
                )

            item.update(updates)
            save_menu(menu)

            return {
                "message": "Menu item updated successfully",
                "item": item
            }

    raise HTTPException(
        status_code=404,
        detail="Menu item not found."
    )


@router.delete("/{item_id}")
def delete_menu_item(item_id: str):
    menu = load_menu()

    for index, item in enumerate(menu):
        if item["item_id"] == item_id:
            deleted_item = menu.pop(index)
            save_menu(menu)

            return {
                "message": "Menu item deleted successfully",
                "item": deleted_item
            }

    raise HTTPException(
        status_code=404,
        detail="Menu item not found."
    )
